from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from src.database import Base


class ImeiDeviceOrm(Base):
    __tablename__ = "imei_device"

    id: Mapped[int] = mapped_column(primary_key=True)
    #Производитель/торговая марка устройства (например, XIAOMI, SAMSUNG, APPLE, POCO)
    brand: Mapped[str] = mapped_column(String(128))
    #Код распределения типа (обычно 8 цифр; ведущие нули опускаются для устаревших распределений)
    tac: Mapped[str] = mapped_column(String(16), unique=True, nullable=False)
    #Полное название модели, внутренний номер модели, вариант и год выпуска.
    specs: Mapped[str] = mapped_column(String(500), nullable=False)