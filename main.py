import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from call_function import available_functions, call_function
from prompts import system_prompt

def main():
    # Set up the Argument Parser 
    parser = argparse.ArgumentParser(description="AI Code Assistant")

    # Define "user_prompt" as a positional argument
    parser.add_argument("user_prompt", type=str, help="Prompt to send to Gemini")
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
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    if args.verbose:
        print(f"User prompt: {args.user_prompt}\n")

    generate_content(client, messages, args.verbose)

def generate_content(client, messages, verbose):
    # 1. Limit the loop to 20 iterations to prevent infinite token spend
    for i in range(20):
        # 2. Call the model with the CURRENT state of messages
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                tools=available_functions,
            ),
        )
    
        if not response.usage_metadata:
            raise RuntimeError("Gemini API response appears to be malformed")

        if verbose:
            print(f"--- Iteration {i+1} ---")
            print("Prompt tokens:", response.usage_metadata.prompt_token_count)
            print("Response tokens:", response.usage_metadata.candidates_token_count)

        # 3. CRITICAL: Add the model's response (candidates) to the message history
        # The model needs to "remember" its own tool calls in the next loop
        for candidate in response.candidates:
            messages.append(candidate.content)

        # 4. Check for an exit condition (The "Final Answer")
        if not response.function_calls:
            print("\nFinal Response:")
            print(response.text)
            return
    
        # 5. Execute tools if the model requested them
        function_responses = []
        for function_call in response.function_calls:
            response_part = call_function(function_call, verbose)

            # Basic validation of the tool output
            if not response_part.function_response:
                raise RuntimeError(f"Empty function response for {function_call.name}")
        
            if verbose:
                print(f"-> {response_part.function_response.response}")
        
            # Collect the "Part" object containing the function response
            function_responses.append(response_part)

        # 6. Add the tool results back to the message history as a 'user' role
        # This acts as the "observation" the model sees in the next iteration
        messages.append(types.Content(role="user", parts=function_responses))

    # 7. If we finish 20 loops without a final response, it failed
    print("Error: Agent reached maximum iteration limit without a final answer.")
    exit(1)

if __name__ == "__main__":
    main()
