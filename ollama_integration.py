import sys
import requests
from requests.exceptions import ConnectionError, Timeout

def main():
    print("=== Ollama Local API Setup ===")
    print("Ensure you have Ollama running locally (e.g., 'ollama serve' or it's running in the background)")
    
    # Accept user input
    user_input = input("\nEnter your prompt for Ollama: ")
    
    # Target local Ollama URL
    url = "http://localhost:11434/api/generate"
    
    payload = {
        "model": "llama3", # You can change this to any model you have downloaded locally, like 'mistral'
        "prompt": user_input,
        "stream": False
    }
    
    try:
        print("\nSending request to local Ollama instance...")
        # Send request to the local API
        response = requests.post(url, json=payload, timeout=60)
        
        # Raise an exception for HTTP errors
        response.raise_for_status()
        
        # Display the response
        response_data = response.json()
        print("\n--- Response ---")
        print(response_data.get("response", "No response text found."))
        print("----------------")
        
    except ConnectionError:
        print("\nError: Could not connect to Ollama. Make sure the Ollama application is running on your machine.")
    except Timeout:
        print("\nError: The request to Ollama timed out. The model might still be loading or processing.")
    except requests.exceptions.HTTPError as errHTTP:
        print(f"\nHTTP Error occurred: {errHTTP}")
        # Often occurs if the model is not found
        if response.status_code == 404:
            print("Hint: The model 'llama3' might not be downloaded. Run `ollama run llama3` in your terminal to download it.")
    except Exception as e:
        print(f"\nUnexpected Error: {e}")

if __name__ == "__main__":
    main()
