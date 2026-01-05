from google import genai
client = genai.Client(api_key="Your_API_key")
my_file = client.files.upload(file="casestudy.jpg")
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=[my_file, "Tell me about this image."],
)
print(response.text)
