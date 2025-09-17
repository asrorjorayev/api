from fastapi import APIRouter
from database import Sessionclient,CaruselAd,ConsultationCreate,FreeConsultation
dashboard_router = APIRouter()

@dashboard_router.get("/carusel")
def  get_carusel():
    with Sessionclient() as db:
        carusels=db.query(CaruselAd).all()
        data={
            "status": True,
            "message": "Carusel ma'lumotlari",
            "data": carusels
        }
        return data
    

@dashboard_router.post("/create-consultation")
def create_consultation(consultation:ConsultationCreate):
    with Sessionclient() as db:
        new_consultation=FreeConsultation()
        new_consultation.full_name=consultation.full_name
        new_consultation.phone_number=consultation.phone_number
        db.add(new_consultation)
        db.commit()
        db.refresh(new_consultation)
        data= {
            "status":True,
            "message":"Muvaffaqiyatli saqlandi",
            "data":new_consultation
        }
        return data