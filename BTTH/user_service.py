from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models import DocumentModel
from schemas import DocumentCreate

def get_documents(db: Session):
    documents = db.query(DocumentModel).all()

    return {
        "message": "Lấy tài liệu thành công",
        "data": documents
    }
def create_document(item: DocumentCreate, db: Session):
    new_document = DocumentModel(
        title=item.title,
        subject=item.subject,
        document_type=item.document_type,
        file_url=item.file_url
    )

    db.add(new_document)
    db.commit()
    db.refresh(new_document)

    return {
        "message": "Tạo tài liệu thành công",
        "data": new_document
    }
def delete_document(document_id: int, db: Session):
    document = db.query(DocumentModel).filter(
        DocumentModel.id == document_id
    ).first()

    if document is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy tài liệu")

    db.delete(document)
    db.commit()

    return {
        "message": "Xoá tài liệu thành công"
    }