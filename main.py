from langchain_google_genai import ChatGoogleGenerativeAI
from prompts import prompt
from models import MedicalCategory
from langchain.output_parsers import EnumOutputParser
from langchain.schema import StrOutputParser
from utils import clean_output

from dotenv import load_dotenv
load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-pro", temperature=0)
parser = EnumOutputParser(enum=MedicalCategory)

chain = (
    prompt
    | llm
    | StrOutputParser()  
    | (lambda x: parser.parse(clean_output(x)))  
)

symptoms = input("\nEnter your symptoms: ")

response = chain.invoke({
    "categories": ", ".join([c.value for c in MedicalCategory]),
    "symptoms": symptoms
})

print(f"\n{response.value}\n")

