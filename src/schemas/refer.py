from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from s3p_sdk.types import S3PRefer


class ReferItem(BaseModel):
    """
    Объект Источника

    id: int
    name: str | None
    type: str | None
    loaded: datetime | None
    """

    id: int = Field(..., description="Идентификатор источника")
    name: Optional[str] = Field(None, description="Название источника")
    type: Optional[str] = Field(None, description="Тип источника")
    loaded: Optional[datetime] = Field(None, description="Дата и время добавления источника")

    class Config:
        json_schema_extra = {
            "example": {
                "id": 25,
                "name": "finextra",
                "type": None,
                "loaded": None
            }
        }

    def s3p(self) -> S3PRefer:
        return S3PRefer(
            id=self.id,
            name=self.name,
            type=self.type,
            loaded=self.loaded,
        )
