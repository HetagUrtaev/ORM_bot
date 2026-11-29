import asyncio
import csv
import io
import aiohttp
from sqlalchemy.dialects.postgresql import insert

from src.database import async_session_maker
from src.models import ImeiDeviceOrm


"""
Служебный скрипт для первичного наполнения и обновления справочника TAC-кодов (IMEI)
в базе данных PostgreSQL из открытого репозитория GitHub (MoazEb/tac-database).

Запуск из корня проекта:
    python -m src.utils.import_imei

Особенности работы:
- Загружает CSV-файл в память асинхронно через aiohttp.
- Дополняет устаревшие 6–7-значные TAC-коды ведущими нулями до 8 цифр.
- Выполняет пакетную вставку (Batch Upsert по 5000 записей) с пропуском дубликатов
  (ON CONFLICT DO NOTHING), поэтому безопасен для повторного запуска.
"""

TAC_CSV_URL = "https://raw.githubusercontent.com/MoazEb/tac-database/refs/heads/main/tac_full.csv"

BATCH_SIZE = 5000


async def download_csv_text(url: str) -> str:
    timeout = aiohttp.ClientTimeout(total=60)
    async with aiohttp.ClientSession(timeout=timeout) as session:
        async with session.get(url) as response:
            response.raise_for_status()
            return await response.text(encoding="utf-8", errors="ignore")


async def save_batch(batch: list[dict]) -> None:
    if not batch:
        return

    async with async_session_maker() as session:
        stmt = (
            insert(ImeiDeviceOrm)
            .values(batch)
            .on_conflict_do_nothing(index_elements=["tac"])
        )
        await session.execute(stmt)
        await session.commit()  # Фиксируем транзакцию в базе


async def import_tac_database() -> None:
    print("⏳ Скачиваю справочник TAC с GitHub...")
    csv_text = await download_csv_text(TAC_CSV_URL)
    print("✅ Файл загружен в память. Начинаю разбор и запись в БД...")

    virtual_file = io.StringIO(csv_text)

    reader = csv.DictReader(virtual_file)

    batch: list[dict] = []
    total_processed = 0

    for row in reader:
        raw_tac = (row.get("TAC") or "").strip()
        raw_brand = (row.get("Brand") or "").strip()
        raw_specs = (row.get("SPECS") or "").strip()

        if not raw_tac or not raw_brand:
            continue

        if raw_tac.isdigit() and len(raw_tac) < 8:
            raw_tac = raw_tac.zfill(8)

        batch.append(
            {
                "brand": raw_brand[:128],
                "tac": raw_tac[:16],
                "specs": (raw_specs or "Модель не указана")[:500],
            }
        )

        if len(batch) >= BATCH_SIZE:
            await save_batch(batch)
            total_processed += len(batch)
            print(f"📦 Обработано строк: {total_processed}...")
            batch.clear()

    if batch:
        await save_batch(batch)
        total_processed += len(batch)

    print(f"🎉 Готово! Всего обработано записей из CSV: {total_processed}")


if __name__ == "__main__":
    asyncio.run(import_tac_database())
