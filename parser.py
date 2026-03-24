from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from pydantic import BaseModel
import os
from dotenv import load_dotenv

load_dotenv()

class Resume(BaseModel):
    name:str
    skills:list[str]
    experience:str

parser=PydanticOutputParser(pydantic_object=Resume)

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

prompt = PromptTemplate(
    template="""
    Extract the following from the resume:
    - name
    - skills(as a list)
    - experience
    
    Resume:
    {text}
    {format_instructions}
    """,
    input_variables=["text"],
    partial_variables={"format_instructions": parser.get_format_instructions()}
)
chain=prompt|llm|parser

def parse_resume(text):
    return chain.invoke({"text": text})