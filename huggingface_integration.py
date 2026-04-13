import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

# Load environment variables
load_dotenv()

def main():
    print("=== Hugging Face API Setup ===")
    api_key = os.getenv("HUGGINGFACE_API_KEY")
    
    if not api_key or api_key == "your_huggingface_api_key_here":
        print("Error: Please set your HUGGINGFACE_API_KEY in the .env file.")
        return

    try:
        # Initialize Hugging Face client
        client = InferenceClient(api_key=api_key)
        
        # Accept user input
        user_input = input("\nEnter your prompt for Hugging Face: ")
        
        print("\nSending request to Hugging Face API...")
        # Send request to a specific model via API
        messages = [{"role": "user", "content": user_input}]
        
        response = client.chat_completion(
            model="mistralai/Mistral-7B-Instruct-v0.2",
            messages=messages,
            max_tokens=500
        )
        
        # Display the response
        print("\n--- Response ---")
        print(response.choices[0].message.content)
        print("----------------")
        
    except Exception as e:
        # Handle API errors properly
        print(f"\nHugging Face API Error: {e}")

if __name__ == "__main__":
    main()
