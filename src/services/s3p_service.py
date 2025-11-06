from s3p_sdk.types import S3PRefer
from s3p_sdk.types.document import S3PDocument
from ..utils.db_document import Document


def new_document(refer: S3PRefer, doc: S3PDocument) -> S3PDocument:
    new_doc = Document.save_only_new(refer, doc)
    return new_doc

def check_document(refer: S3PRefer, doc: S3PDocument) -> bool:
    result = Document.exists(refer, doc)
    return result

def document(id: int):
    ...