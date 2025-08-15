from dotenv import load_dotenv
import os
import openai

#Load API key
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def chat_with_gpt35(user_message, chat_history):
    """
    Takes user_message and previous chat_history, returns updated chat history.
    """
    chat_history = chat_history or []

    #Prepare messages for GPT-3.5-turbo
    messages = [{"role": "system", "content": "You are a helpful assistant."}]
    for user, bot in chat_history:
        messages.append({"role": "user", "content": user})
        messages.append({"role": "assistant", "content": bot})
    messages.append({"role": "user", "content": user_message})

    #OpenAI API call
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=messages,
        max_tokens=150,
        temperature=0.7
    )

    bot_message = response.choices[0].message.content
    chat_history.append((user_message, bot_message))
    return chat_history, chat_history
