from pydantic import BaseModel

class ConsultationCreate(BaseModel):
    full_name: str
    phone_number: str