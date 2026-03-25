import vertexai
from vertexai.generative_models import GenerativeModel

vertexai.init(project="your-project-id", location="us-central1")

model = GenerativeModel("gemini-1.5-flash")

response = model.generate_content("Provide 3 use cases for Vertex AI in business.")

print("Gemini Response:\n", response.text)
