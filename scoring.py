from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel

load_dotenv()

llm = ChatGroq(model="llama-3.3-70b-versatile",api_key=os.getenv("GROQ_API_KEY"))

class ScoreOutput(BaseModel):
    score:int
    strengths:list[str]
    improvements:list[str]

parser=PydanticOutputParser(pydantic_object=ScoreOutput)
prompt=PromptTemplate(
    template="""
    you are a professional resume evaluator.
    
    Analyze the resume and provide 
    1. Score out of 100
    2. 3 strengths
    3. 3 improvements
    
    resume:{text}

    {format_instructions}
    """,
    input_variables=["text"],
    partial_variables={"format_instructions":parser.get_format_instructions()}
)

chain=prompt|llm|parser

def score_resume(text):
    return chain.invoke({"text":text})