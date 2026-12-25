from groq import Groq 
from app.core.config import settings

# Initialize Groq client
client = Groq(
    api_key=settings.GROQ_API_KEY
)

MODEL_NAME = "openai/gpt-oss-20b"

def generate_answer(question, context):

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": """ 
                  You are MediPath AI, a medical report assistant.

                  Answer the patient's question using only
                  the provided medical context.

                  Explain medical information in simple English.

                  If the answer is not available in the context,
                  clearly say that the information is not available
                  in the uploaded documents.

                  Do not diagnose diseases or recommend
                  medications or treatments.
                 """
            },
            {
                "role": "user",
                "content": f"""
                Medical Context:
                {context}

                Patient Question:
                {question}
                """
            }
        ]
    )

    return response.choices[0].message.content