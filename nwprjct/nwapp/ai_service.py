from openai import OpenAI
import json


# 🔴 Put your real API key here (for now)
def get_client():
    return OpenAI(api_key="YOUR_REAL_API_KEY_HERE")


# 🔹 Generate AI Customer Reply
def generate_customer_reply(user_message):
    try:
        client = get_client()

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "You are an angry customer complaining about a product. Reply like a real frustrated customer."
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {str(e)}"


# 🔹 Evaluate Full Conversation
def evaluate_response(conversation_text):
    try:
        client = get_client()

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": """
You are a customer support trainer.

Evaluate the conversation and return ONLY valid JSON like:
{
  "score": number (0-10),
  "feedback": "text feedback"
}
"""
                },
                {
                    "role": "user",
                    "content": conversation_text
                }
            ]
        )

        result = response.choices[0].message.content

        # Convert string → JSON
        try:
            return json.loads(result)
        except:
            return {
                "score": 0,
                "feedback": result
            }

    except Exception as e:
        return {
            "score": 0,
            "feedback": f"Error: {str(e)}"
        }