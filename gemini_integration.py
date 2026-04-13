import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

def main():
    print("=== Google Gemini API Setup ===")
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key or api_key == "your_gemini_api_key_here":
        print("Error: Please set your GEMINI_API_KEY in the .env file.")
        return

    try:
        # Configure Gemini API
        genai.configure(api_key=api_key)
        
        # Initialize the model
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        # Accept user input
        user_input = input("\nEnter your prompt for Gemini: ")
        
        print("\nSending request to Google Gemini API...")
        # Send request to the API
        response = model.generate_content(user_input)
        
        # Display the response
        print("\n--- Response ---")
        print(response.text)
        print("----------------")
        
    except Exception as e:
        # Handle API errors properly
        print(f"\nGemini API Error: {e}")

if __name__ == "__main__":
    main()
