import os
from dotenv import load_dotenv
from groq import Groq, GroqError

# Load environment variables from .env file
load_dotenv()

def main():
    print("=== Groq API Setup ===")
    api_key = os.getenv("GROQ_API_KEY")
    
    if not api_key or api_key == "your_groq_api_key_here":
        print("Error: Please set your GROQ_API_KEY in the .env file.")
        return

    try:
        # Initialize Groq client
        client = Groq(api_key=api_key)
        
        # Accept user input
        user_input = input("\nEnter your prompt for Groq: ")
        
        print("\nSending request to Groq API...")
        # Send request to the API
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": user_input,
                }
            ],
            model="mixtral-8x7b-32768",
        )
        
        # Display the response
        print("\n--- Response ---")
        print(chat_completion.choices[0].message.content)
        print("----------------")
        
    except GroqError as e:
        # Handle API errors properly
        print(f"\nGroq API Error: {e}")
    except Exception as e:
        # Handle other unexpected errors
        print(f"\nUnexpected Error: {e}")

if __name__ == "__main__":
    main()
