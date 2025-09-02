from openai import OpenAI

# Initialize the client with API key and base URL
client = OpenAI(
    base_url="https://api.aimlapi.com/v1",  # Ensure this is the correct API base
    api_key="04b1b3afdeff474299de9d0a77296342"
)

# Creating a chat completion request
completion = client.chat.completions.create(
    model="gpt-4o",  # Updated to GPT-4o from documentation
    messages=[
        {"role": "system", "content": "You are a virtual assistant named Jarvis, skilled in general tasks like Alexa and Google Assistant."},
        {"role": "user", "content": "What is the capital of India ?"}  # Example query
    ]
)

# Print the assistant's response
print(completion.choices[0].message.content)
