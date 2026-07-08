from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import engine, Base, get_db
from schemas import (DocumentCreate,GetDocumentsResponse,CreateDocumentResponse,DeleteDocumentResponse)
from user_service import (get_documents,create_document,delete_document)

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/documents", response_model=GetDocumentsResponse)
def read_documents(db: Session = Depends(get_db)):
    return get_documents(db)


@app.post("/documents", response_model=CreateDocumentResponse)
def add_document(item: DocumentCreate, db: Session = Depends(get_db)):
    return create_document(item, db)


@app.delete("/documents/{document_id}", response_model=DeleteDocumentResponse)
def remove_document(document_id: int, db: Session = Depends(get_db)):
    return delete_document(document_id, db)