import re

# Basic medical entities
DISEASES = [
    "diabetes",
    "asthma",
    "cancer",
    "leukemia",
    "hypertension",
    "covid",
    "arthritis",
    "anemia"
]

SYMPTOMS = [
    "fever",
    "cough",
    "headache",
    "fatigue",
    "pain",
    "bleeding",
    "nausea",
    "vomiting"
]

TREATMENTS = [
    "surgery",
    "chemotherapy",
    "radiation",
    "insulin",
    "medicine",
    "therapy",
    "antibiotics"
]


def recognize_entities(text):
    text = text.lower()

    entities = {
        "Diseases": [],
        "Symptoms": [],
        "Treatments": []
    }

    for disease in DISEASES:
        if re.search(rf"\b{disease}\b", text):
            entities["Diseases"].append(disease)

    for symptom in SYMPTOMS:
        if re.search(rf"\b{symptom}\b", text):
            entities["Symptoms"].append(symptom)

    for treatment in TREATMENTS:
        if re.search(rf"\b{treatment}\b", text):
            entities["Treatments"].append(treatment)

    return entities