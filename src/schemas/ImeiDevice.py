from pydantic import BaseModel, ConfigDict, Field


class ImeiDeviceSchema(BaseModel):
    brand: str = Field(..., max_length=128)
    tac: str = Field(..., min_length=8, max_length=16)
    specs: str = Field(..., max_length=500)

    model_config = ConfigDict(from_attributes=True)
