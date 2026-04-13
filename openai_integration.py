import os
from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

# Load environment variables from .env file
load_dotenv()

def main():
    print("=== OpenAI API Setup ===")
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key or api_key == "your_openai_api_key_here":
        print("Error: Please set your OPENAI_API_KEY in the .env file.")
        return

    try:
        # Initialize OpenAI client
        client = OpenAI(api_key=api_key)
        
        # Accept user input
        user_input = input("\nEnter your prompt for OpenAI: ")
        
        print("\nSending request to OpenAI API...")
        # Send request to the API
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": user_input}
            ]
        )
        
        # Display the response
        print("\n--- Response ---")
        print(response.choices[0].message.content)
        print("----------------")
        
    except OpenAIError as e:
        # Handle API errors properly
        print(f"\nOpenAI API Error: {e}")
    except Exception as e:
        print(f"\nUnexpected Error: {e}")

if __name__ == "__main__":
    main()
