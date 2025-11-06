import random

from typing import Annotated, Literal
from fastapi import APIRouter, HTTPException, Query

from ..schemas.refer import ReferItem
from ..services import s3p_service
from ..schemas.document import DocumentItem

router = APIRouter(prefix="/documents", tags=["documents"])

@router.post("/new")
def new_document(refer: ReferItem, document: DocumentItem):
    # Добавление документа
    new_document = s3p_service.new_document(refer.s3p(), document.s3p())
    return {"status": "ok", "id": new_document.id, "hash": hash((new_document.title, new_document.link, new_document.published))}

@router.post("/exists")
def exists_document(refer: ReferItem, document: DocumentItem):
    # Проверка документа
    result = s3p_service.check_document(refer.s3p(), document.s3p())
    return {"status": result}
