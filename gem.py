# from google import genai
# from google.genai import types
#
# import requests
#
# image_path = "https://media.geeksforgeeks.org/wp-content/uploads/List-Slicing.jpg"
# image_bytes = requests.get(image_path).content
# image = types.Part.from_bytes(
#   data=image_bytes, mime_type="image/jpeg"
# )
# client = genai.Client(api_key="AIzaSyBbmI9J-6g6n5voIks2PLXjxqSW9o63Dqo")
# response = client.models.generate_content(
#     model="gemini-2.5-flash",
#     contents=["What is this image? Explain in short(5 lines). Remove asterisk, hashtags while giving output", image],
# )
# print(response.text)
from google import genai

client = genai.Client(api_key="AIzaSyBbmI9J-6g6n5voIks2PLXjxqSW9o63Dqo")
my_file = client.files.upload(file="casestudy.jpg")
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=[my_file, "Tell me about this image."],
)
print(response.text)
