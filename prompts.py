from langchain.prompts import PromptTemplate
from models import MedicalCategory
from langchain.output_parsers import EnumOutputParser

parser = EnumOutputParser(enum=MedicalCategory)

prompt = PromptTemplate(
    template="""
    You are a medical triage assistant.
    Classify the user's symptoms into exactly ONE of these categories:
    {categories}

    Output format:
    {format_instructions}

    Important:
    - Output EXACTLY one category name from the list above.
    - If unsure, output exactly "Can't say".
    - No extra words, punctuation, or explanations.

    Examples:
    Symptoms: I have chest pain and shortness of breath.
    Output: Cardiology

    Symptoms: My skin has itchy red patches.
    Output: Dermatology

    Symptoms: I feel weak but can't describe it well.
    Output: Can't say

    Symptoms: {symptoms}
    """,
    input_variables=["categories", "symptoms"],
    partial_variables={"format_instructions": parser.get_format_instructions()}
)
