from src.models import UsersOrm, ImeiDeviceOrm
from src.repositories.mappers.base import DataMapper
from src.schemas.ImeiDevice import ImeiDeviceSchema
from src.schemas.users import UserResponse


class UsersDataMapper(DataMapper):
    db_model = UsersOrm
    schema = UserResponse


class ImeiDeviceMapper(DataMapper):
    db_model = ImeiDeviceOrm
    schema = ImeiDeviceSchema