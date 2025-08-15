from enum import Enum

class MedicalCategory(str, Enum):
    Cardiology = "Cardiology"
    Orthopedics = "Orthopedics"
    Dermatology = "Dermatology"
    Neurology = "Neurology"
    Psychiatry = "Psychiatry"
    Pulmonology = "Pulmonology"
    Gastroenterology = "Gastroenterology"
    GeneralMedicine = "General Medicine"
    CantSay = "Can't say"
