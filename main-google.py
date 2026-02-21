import os
from dotenv import load_dotenv
import argparse
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError("No API key found")

client = genai.Client(api_key=api_key)

def main():
    parser = argparse.ArgumentParser(description="Chatbot powered by Gemini")
    parser.add_argument("user_prompt", type=str, help="Your question or prompt for the chatbot")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt,
            temperature=0
        )
    )
        
    if response.usage_metadata is None:
        raise RuntimeError("API request failed: usage_metadata is None")
    
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    
    # Check for function calls
    if response.candidates[0].content.parts[0].function_call:
        function_results = []
        
        for part in response.candidates[0].content.parts:
            if part.function_call:
                # Call the function
                function_call_result = call_function(part.function_call, verbose=args.verbose)
                
                # Validate result
                if not function_call_result.parts:
                    raise RuntimeError("Function call returned no parts")
                
                if function_call_result.parts[0].function_response is None:
                    raise RuntimeError("Function response is None")
                
                if function_call_result.parts[0].function_response.response is None:
                    raise RuntimeError("Function response.response is None")
                
                # Add to results list
                function_results.append(function_call_result.parts[0])
                
                # Print result if verbose
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
    else:
        # No function calls, print text response
        print(response.text)

if __name__ == "__main__":
    main()