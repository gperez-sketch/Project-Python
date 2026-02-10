from google import genai
from google.genai import types

client = genai.Client(api_key="iZAsYbMJqSiGSLDiwoRmBabssBDAYOcvpgYzKS")  # clave falsa

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    config=types.GenerateContentConfig(system_instruction="Responde cualquier duda."),
    contents="Como uso la api de gemini studio en python",
)

print(response.text)
