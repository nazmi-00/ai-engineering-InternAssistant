
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

context = """
Document ID: TEST001
Document title: Internship Practice Guideline

The internship report must be submitted to the Faculty Coordinator.
"""

question = "What is the exact monthly internship allowance?"

prompt = f"""
You are InternAssistant, an assistant for UTM undergraduate students.

Answer the question using ONLY the provided document context.

If the answer is not available in the context, say:
"Information not found in the provided documents."

Always identify the supporting document ID.

DOCUMENT CONTEXT:
{context}

QUESTION:
{question}
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

print("QUESTION:", question)
print("\nGEMINI ANSWER:")
print(response.text)

