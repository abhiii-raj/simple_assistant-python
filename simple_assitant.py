from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

#OpenAi standard
client = OpenAI(    
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

response = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[
        {
            "role": "user", #who is speaking
            "content": "Hii my name is Abhi Raj, how are you ?"
        }
    ]
)

print("The Response: ")
print(response.choices[0].message.content) #Response from the model
