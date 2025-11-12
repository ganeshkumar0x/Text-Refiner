import os
import base64
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI
import uvicorn

class MeaningChain:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found")
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            api_key=api_key
        )

    def refine_message(self, text: str) -> str:
        text = text.strip()
        if not text:
            return "Empty input"
        prompt = (
            "You are an assistant that refines short human-written messages.\n"
            "The input may contain a tone indicator (like 'friendly', 'official', 'casual', etc.) "
            "somewhere in the text.\n"
            "Rewrite the message to be clear, natural, and well-formatted for sending in a chat "
            "or WhatsApp group, maintaining the detected tone.\n"
            "Return ONLY the refined message text — no explanations or additional comments.\n\n"
            f"Message:\n{text}"
        )
        try:
            response = self.llm.invoke(prompt)
            return response.content.strip()
        except Exception as e:
            return f"Error: {e}"

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

meaning_chain = MeaningChain()

class TextPayload(BaseModel):
    text_b64: str

@app.post("/refine")
async def refine(payload: TextPayload):
    text = base64.b64decode(payload.text_b64).decode("utf-8")
    if not text.strip():
        return {"result": "Empty input"}
    result = meaning_chain.refine_message(text)
    return {"result": result}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
