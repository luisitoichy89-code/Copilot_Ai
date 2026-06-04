from fastapi import APIRouter

router = APIRouter()

@router.post("/chat")
def chat(data: dict):
    return {"response": "Copilot funcionando OK"}
