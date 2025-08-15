from models import MedicalCategory
from string import punctuation

def safe_parser(output: str):
    cleaned = output.strip()
    if cleaned not in [c.value for c in MedicalCategory]:
        return MedicalCategory.CantSay
    return MedicalCategory(cleaned)

def clean_output(text):
    text = text.strip()
    if text.endswith(tuple(punctuation)):
        text = text[:-1]
    return text