from pydantic import BaseModel

class DocumentCreate(BaseModel):
    title: str
    subject: str
    document_type: str
    file_url: str

class DocumentData(BaseModel):
    id: int
    title: str
    subject: str
    document_type: str
    file_url: str

    class Config:
        from_attributes = True

class GetDocumentsResponse(BaseModel):
    message: str
    data: list[DocumentData]

class CreateDocumentResponse(BaseModel):
    message: str
    data: DocumentData

class DeleteDocumentResponse(BaseModel):
    message: str