import os
from fastapi import FastAPI,HTTPException
from dotenv import load_dotenv
import google.generativeai as genai
from model import TextPrompt
#config .env
load_dotenv()
#getting apikey
API_KEY=os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise RuntimeError("Gemini key not found") # or Key Error
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-flash-latest")
app = FastAPI()
@app.post("/") #127.0.0.1:8000/ {"Prompt"}
async def user_response(userinfo:TextPrompt):
    try:
        response=model.generate_content(f"{userinfo.prompt} and other info {userinfo.genre} {userinfo.tone} {userinfo.audience}  {userinfo.setting} {userinfo.ending} ")
        if not response:
            raise ValueError("Gemini gives empty result")
        return {"output":response.text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))  