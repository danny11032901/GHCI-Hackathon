from fastapi import APIRouter, Form, Depends
from twilio.twiml.messaging_response import MessagingResponse
from ..services.twilio_client import TwilioClient
from ..services.nlp_service import NlpService
from ..config import settings

router = APIRouter()

def get_services():
    return {
        "twilio": TwilioClient(
            settings.TWILIO_ACCOUNT_SID, 
            settings.TWILIO_AUTH_TOKEN,
            settings.TWILIO_PHONE_NUMBER
        ),
        "nlp": NlpService(
            model_name=settings.EMBEDDING_MODEL_NAME,
            kb_path="data/kb.csv",
        )
    }

@router.post("/")
async def sms_webhook(
    From: str = Form(...), 
    Body: str = Form(...),
    services=Depends(get_services)
):
    """Handle inbound SMS from Twilio."""
    nlp: NlpService = services["nlp"]

    reply_text = await nlp.handle_text(Body, user_id=From)

    resp = MessagingResponse()
    resp.message(reply_text)
    return str(resp)
