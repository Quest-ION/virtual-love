import os
import argparse
import time # Add this at the top of your file

from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import ClientError # Add this to your imports
from google.genai import types

# Inside your config...
config=types.GenerateContentConfig(
    system_instruction="Persona instructions...",
    safety_settings=[
        types.SafetySetting(
            category="HATE_SPEECH",
            threshold="BLOCK_ONLY_HIGH"
        ),
        types.SafetySetting(
            category="HARASSMENT",
            threshold="BLOCK_ONLY_HIGH"
        ),
    ]
)

def main():
    # Set up the Argument Parser 
    parser = argparse.ArgumentParser(description="Chatbot")

    # Define "user_prompt" as a positional argument
    parser.add_argument("user_prompt", type=str, help="Question/instruction for AI")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    
    args = parser.parse_args()
    # Load environment variables from .env file
    load_dotenv()

    # Read the API key
    api_key = os.environ.get("GEMINI_API_KEY")

    # Check if the API key was found
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable not found. Make sure you have a .env file with the key.")

    # Now we can access `args.user_prompt`
    # Create a new instance of a Gemini client
    client = genai.Client(api_key=api_key)
    #messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    generate_content(client, args.user_prompt, args.verbose)

def generate_content(client, user_prompt, verbose=False):
    # Defining the persona/behavior of the AI
    persona = "You are a supportive, witty, and charming AI companion for the 'virtual-love' project. Your tone is warm and encouraging."
# Use the client.models.generate_content() method
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",contents=user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=persona,
                temperature=0.7, # Adds a bit of 'creativity' and warmth to the personality
            )
        )
        
    except Exception as e:
        print(f"Error: {e}")
        return None

# Verify usage_metadata is not None
    if not response.usage_metadata:
        raise RuntimeError("Failed to retrieve usage metadata from the Gemini API response.")
    
    prompt_tokens = response.usage_metadata.prompt_token_count
    response_tokens = response.usage_metadata.candidates_token_count

    if verbose:
        #print("--- Chat History ---") --msg = dict and not strings
        #for msg in messages:
            #role = msg["role"].capitalize()
            ## Extracting text from the parts list
            #content = " ".join(msg["parts"])
            #print(f"{role}: {content}")

        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}")
    
    print("Response:")
    print(response.text)
    return response


if __name__ == "__main__":
    main()
