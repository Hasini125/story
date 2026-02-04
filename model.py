from pydantic import BaseModel 

class UserPrompt(BaseModel):
    inputToken:str
    main:str
class TextPrompt(BaseModel):
    prompt:str
    genre:str
    tone:str
    audience:str
    setting:str
    ending:str