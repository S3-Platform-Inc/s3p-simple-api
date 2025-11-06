from datetime import datetime
from typing import Optional, Dict, Any, List
from pydantic import BaseModel, HttpUrl, Field, AnyUrl
from s3p_sdk.types import S3PDocument


class DocumentItem(BaseModel):
    """
    Объект документа
    """

    id: Optional[int] = Field(None, description="Идентификатор документа")
    title: str = Field(..., description="Заголовок документа")
    link: AnyUrl = Field(..., description="Ссылка на оригинал документа")
    published: datetime = Field(..., description="Дата и время публикации")

    abstract: Optional[str] = Field(None, description="Аннотация или Summary документа")
    text: Optional[str] = Field(None, description="Основной контент документа")
    storage: Optional[str] = Field(None, description="Ссылка на оригинал документа")
    other: Optional[Dict[str, Any]] = Field(
        None, description="Дополнительные метаданные"
    )
    loaded: Optional[datetime] = Field(None, description="Дата и время обработки")

    class Config:
        json_schema_extra = {
            "example": {
                "id": None,
                "title": "Flywire raises $100m",
                "link": "https://www.finextra.com/newsarticle/32449/flywire-raises-100m",
                "published": "2018-07-26T00:00:00Z",
                "abstract": "Payments processor Flywire has raised $100 million in a Series D funding round led by Singapore's Temasek and joined by Bain Capital Ventures and F-Prime Capital.",
                "text": None,
                "storage": None,
                "other": {"cat" : "newsarticle", "comp" : "Flywire", "lead_ch" : None, "chan" : "Payments, Retail Banking", "kwds" : None, "cat_name" : None, "cat_desc" : None, "tw" : "2", "lin" : "2", "fb" : "0", "com" : "0"},
                "loaded": None
            }
        }

    def s3p(self) -> S3PDocument:
        return S3PDocument(
            id=self.id,
            title=self.title,
            link=self.link.encoded_string(),
            published=self.published,
            abstract=self.abstract,
            text=self.text,
            storage=self.storage,
            other=self.other,
            loaded=self.loaded,
        )