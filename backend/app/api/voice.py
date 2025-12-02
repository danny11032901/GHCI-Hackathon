from fastapi import APIRouter, Form, Depends
from twilio.twiml.voice_response import VoiceResponse
from ..services.twilio_client import TwilioClient
from ..services.stt import STTService
from ..services.tts import TTSService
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
        "stt": STTService(),
        "tts": TTSService(),
        "nlp": NlpService(
            model_name=settings.EMBEDDING_MODEL_NAME,
            kb_path="data/kb.csv",
        )
    }

@router.post("/webhook")
async def voice_webhook(
    CallSid: str = Form(...),
    services=Depends(get_services)
):
    """Initial greeting when call connects."""
    resp = VoiceResponse()
    resp.say("Welcome to Community Connect AI. Please say your question after the beep.")
    resp.record(
        action="/voice/process",
        play_beep=True,
        timeout=3,
        max_length=8
    )
    return str(resp)


@router.post("/process")
async def voice_process(
    RecordingUrl: str = Form(...),
    From: str = Form(...),
    services=Depends(get_services)
):
    """
    Converts the recording → text → NLP → TTS → plays audio response.
    """
    stt: STTService = services["stt"]
    tts: TTSService = services["tts"]
    nlp: NlpService = services["nlp"]

    user_text = await stt.transcribe(RecordingUrl)
    reply_text = await nlp.handle_text(user_text, user_id=From)
    audio_url = await tts.generate(reply_text)

    resp = VoiceResponse()
    resp.play(audio_url)
    return str(resp)
