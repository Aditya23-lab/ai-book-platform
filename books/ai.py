import requests

LM_STUDIO_URL = "http://127.0.0.1:1234/v1/chat/completions"


def generate_summary(description):
    prompt = f"Summarize this book in 3 lines:\n{description}"

    response = requests.post(
        LM_STUDIO_URL,
        json={
            "model": "mistral-7b-instruct-v0.2",
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.7
        }
    )

    result = response.json()
    return result["choices"][0]["message"]["content"]
def generate_recommendation(description):
    prompt = f"If I like this book, suggest 3 similar books:\n{description}"

    response = requests.post(
        LM_STUDIO_URL,
        json={
            "model": "mistral-7b-instruct-v0.2",
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.7
        }
    )

    result = response.json()
    return result["choices"][0]["message"]["content"]
def generate_genre(description):
    response = requests.post(
        "http://127.0.0.1:1234/v1/chat/completions",
        json={
            "model": "mistral-7b-instruct-v0.2",
            "messages": [
                {
                    "role": "user",
                    "content": f"""
You are a classification system.

Return ONLY ONE word from this list:
Fiction, Romance, Thriller, Sci-Fi, History, Business

DO NOT explain.
DO NOT write a sentence.

Description:
{description}

Answer:
"""
                }
            ],
            "temperature": 0,
            "max_tokens": 5
        }
    )

    try:
        return response.json()["choices"][0]["message"]["content"].strip()
    except:
        return "Unknown"
