import os
import requests
from dotenv import load_dotenv

load_dotenv()

backend_url = os.environ.get(
    'backend_url', default="http://localhost:3030"
)
sentiment_analyzer_url = os.environ.get(
    'sentiment_analyzer_url',
    default="http://localhost:5050/"
)


def get_request(endpoint, **kwargs):
    request_url = backend_url + endpoint
    print(f"GET from {request_url}")
    try:
        response = requests.get(request_url, params=kwargs, timeout=10)
        return response.json()
    except Exception as err:
        print(f"Network exception occurred: {err}")
        return None


def analyze_review_sentiments(text):
    if not text:
        return {"sentiment": "neutral"}
    request_url = sentiment_analyzer_url + "analyze/" + text
    try:
        response = requests.get(request_url, timeout=10)
        return response.json()
    except Exception as err:
        print(f"Unexpected error: {err}")
        print("Network exception occurred")
        return {"sentiment": "neutral"}


def post_review(data_dict):
    request_url = backend_url + "/insert_review"
    try:
        response = requests.post(request_url, json=data_dict, timeout=10)
        return response.json()
    except Exception as err:
        print(f"Network exception occurred: {err}")
        return None
