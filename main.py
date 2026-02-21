import os
from dotenv import load_dotenv
import argparse
from zhipuai import ZhipuAI
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("ZHIPU_API_KEY")

if api_key is None:
    raise RuntimeError("No API key found")

client = ZhipuAI(
    api_key=api_key,
    base_url="https://open.bigmodel.cn/api/coding/paas/v4"
)

def main():
    parser = argparse.ArgumentParser(description="Chatbot powered by GLM")
    parser.add_argument("user_prompt", type=str, help="Your question or prompt for the chatbot")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt}
    ]

    for _ in range(20):
        response = client.chat.completions.create(
            
            model="glm-4.7",      
            messages=messages,
            tools=available_functions,
            temperature=0
        )

        if response.usage is None:
            raise RuntimeError("API request failed: usage is None")

        if args.verbose:
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")

        message = response.choices[0].message

        if message.tool_calls:
            # serialize tool_calls properly
            messages.append({
                "role": "assistant",
                "content": message.content or "",
                "tool_calls": [
                    {
                        "id": tc.id,
                        "type": "function",
                        "function": {
                            "name": tc.function.name,
                            "arguments": tc.function.arguments
                        }
                    }
                    for tc in message.tool_calls
                ]
            })

            for tool_call in message.tool_calls:
                function_call_result = call_function(tool_call.function, verbose=args.verbose)
                if args.verbose:
                    print(f"-> {function_call_result}")
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": function_call_result
                })
        else:
            # No more function calls, print final response
            print("Final response:")
            print(message.content)
            break
    else:
        # this runs if the loop completes without breaking
        print("Error: max iterations reached without final response")
        exit(1)
if __name__ == "__main__":
    main()