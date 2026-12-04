from src.exceptions import ImeiValidationError
from src.services.base import BaseService


def normalize_imei(raw_bin: str) -> str:  # покрыть тестом
    digits = "".join(c for c in raw_bin if c.isascii() and c.isdigit())
    if len(digits) < 8 or len(digits) > 15:
        raise ImeiValidationError

    return digits[:8]


class ImeiDeviceService(BaseService):

    async def get_one_or_none(self, tac_code: str):

        code = normalize_imei(tac_code)
        return await self.db.ImeiDevice.get_one_or_none(tac=code)