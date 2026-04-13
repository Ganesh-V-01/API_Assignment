import os
from dotenv import load_dotenv
import cohere
from cohere.errors import CohereAPIError, CohereConnectionError

# Load environment variables
load_dotenv()

def main():
    print("=== Cohere API Setup ===")
    api_key = os.getenv("COHERE_API_KEY")
    
    if not api_key or api_key == "your_cohere_api_key_here":
        print("Error: Please set your COHERE_API_KEY in the .env file.")
        return

    try:
        # Initialize Cohere client
        co = cohere.Client(api_key)
        
        # Accept user input
        user_input = input("\nEnter your prompt for Cohere: ")
        
        print("\nSending request to Cohere API...")
        # Send request to the API
        response = co.chat(
            message=user_input,
            model="command"
        )
        
        # Display the response
        print("\n--- Response ---")
        print(response.text)
        print("----------------")
        
    except CohereAPIError as e:
        # Handle specific Cohere API errors
        print(f"\nCohere API Error: {e}")
    except CohereConnectionError as e:
        # Handle network connection errors
        print(f"\nConnection Error: {e}")
    except Exception as e:
        # Handle other unexpected errors
        print(f"\nUnexpected Error: {e}")

if __name__ == "__main__":
    main()
