import argparse
import os
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function
from config import MAX_ITERS, AGENT_WORKSPACE


def main():

    parser = argparse.ArgumentParser(description="Chat based coding agent")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument(
        "--workdir",
        type=str,
        default=AGENT_WORKSPACE,
        help="target directory where the agent is permitted to run",
    )
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    working_directory = args.workdir
    user_prompt = args.user_prompt

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("Error! Unable to create api key for openrouter")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    # "ajentik" loop
    for _ in range(MAX_ITERS):
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            temperature=0,
            tools=available_functions,
        )

        if response.usage is None:
            raise RuntimeError("Error! openrouter api request failed")

        if args.verbose:
            print(f"User prompt: {user_prompt}")
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")

        message = response.choices[0].message
        messages.append(message)

        if message.tool_calls:
            for tool_call in message.tool_calls:
                result_message = call_function(
                    tool_call, working_directory=working_directory
                )
                if result_message.get("content") == None:
                    raise RuntimeError("Error! calling tool function")
                if args.verbose:
                    print(f"-> {result_message['content']}")
                messages.append(result_message)
        else:
            print(response.choices[0].message.content)
            return

    print("AI couldn't arrive at a solution...try again with a better prompts")
    exit(1)


if __name__ == "__main__":
    main()
