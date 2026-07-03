from google import genai

client = genai.Client(api_key="AIzaSyAMXoctOZhAYyS3kdNmneb1wtjAMf_Q0QM")

question = input("Ask me something: ")

response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents=question
)

print(response.text)