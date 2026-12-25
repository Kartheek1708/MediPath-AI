from app.services.llm_service import client, MODEL_NAME
import json

def classify_document(text):

    response = client.chat.completions.create(
        model=MODEL_NAME,
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": """
                You are a medical document classification assistant.

                Your task is to determine whether the provided
                document is a medical document.

                If it is medical, classify it into one of these categories:
                - Lab Report
                - Scan Report
                - Medical Report

                If it is not medical, reject it.

                Return ONLY valid JSON in this format:

                {
                    "is_medical_document": true,
                    "category": "Lab Report",
                    "document_type": "Complete Blood Count"
                }

                For non-medical documents:

                {
                    "is_medical_document": false,
                    "category": "Unknown",
                    "document_type": "Non-medical document"
                }
                """
            },
            {
                "role": "user",
                "content": f"Classify this document:\n{text}"
            }
        ]
    )

    result = response.choices[0].message.content

    try:
        classification = json.loads(result)

        if not isinstance(classification, dict):
            raise ValueError("Classification response must be a JSON object")

        if not isinstance(classification.get("is_medical_document"), bool):
            raise ValueError("Invalid medical document status")

        allowed_categories = [
            "Lab Report",
            "Scan Report",
            "Medical Report",
            "Unknown"
        ]    

        if classification.get("category") not in allowed_categories:
            raise ValueError("Invalid document category")
        
        if classification["is_medical_document"] is False:
            if classification["category"] != "Unknown":
                raise ValueError("Non-medical document must have Unknown category")

        elif classification["category"] == "Unknown":
            raise ValueError("Medical document must have a valid category")        

        if not isinstance(classification.get("document_type"), str) or not classification["document_type"].strip():
            raise ValueError("Invalid document type")

        return classification

    except (json.JSONDecodeError, TypeError) as error:
        raise ValueError("Invalid LLM classification response") from error            