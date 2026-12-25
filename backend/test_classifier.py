from app.services.document_classifier import classify_document

sample_text = """
RESUME

Name: John Smith

Education:
Bachelor of Technology in Computer Science.

Skills:
Python, Java, React, SQL.

Experience:
Software Developer Intern.
"""

result = classify_document(sample_text)

print("CLASSIFICATION RESULT:")
print(result)