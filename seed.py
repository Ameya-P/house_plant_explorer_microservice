from dotenv import load_dotenv
import os
from google import genai
import json
from pymongo import MongoClient

load_dotenv()
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

gemini_client = genai.Client(api_key=GEMINI_API_KEY)

response = gemini_client.models.generate_content(
    model="gemini-3.1-flash-lite",
    contents= (
        '''
            Generate a list of 100 unique houseplants as a JSON array. Each object must have exactly these fields:
            - common_name: string
            - botanical_name: string  
            - description: a one paragraph description of the plant and any associated fun facts
            - light_needs: one of "bright direct light", "bright indirect light", "medium indirect light", "low light"
            - watering_frequency: one of "drought tolerant", "low to moderate", "keep moist", "keep wet"
            - category: one of "Tropical", "Succulents", "Cacti", "Ferns", "Palms", "Carnivorous", "Flowering", "Edibles"
            - image_id: use the string "placeholder"

            Return only the JSON array, no explanation, no markdown.
        '''
    )
)

data = json.loads(response.text)


MONGO_URI = os.getenv('MONGO_URI')
mongo_client = MongoClient(MONGO_URI)

db = mongo_client["microservices"]
collection = db["house-plant-explorer-service"]

collection.drop()
collection.insert_many(data)

mongo_client.close()
