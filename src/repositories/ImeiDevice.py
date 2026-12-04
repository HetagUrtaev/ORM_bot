from src.models import ImeiDeviceOrm
from src.repositories.base import BaseRepository
from src.repositories.mappers.mappers import ImeiDeviceMapper


class ImeiDeviceRepository(BaseRepository):
    model = ImeiDeviceOrm
    mapper = ImeiDeviceMapper