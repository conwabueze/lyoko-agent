import json

from dotenv import load_dotenv
from openai import OpenAI

from lyoko.core.messages import Message
from lyoko.core.prompts import SYSTEM_PROMPT
from lyoko.core.tracing import tracer
from lyoko.tools.weather import get_weather, tools

load_dotenv()

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

MAX_STEP = 5


@tracer.agent
def run_agent(user_message: str, model: str = "gemma4:latest") -> str:
    """Run the core agent loop for one user turn and return the final text."""
    messages = [
        Message(role="system", content=SYSTEM_PROMPT),
        Message(role="user", content=user_message),
    ]

    steps = 0
    finished = False
    final_text = ""

    while steps < MAX_STEP:
        # Send messages + tool menu to the Brain
        response = client.chat.completions.create(
            model=model, messages=messages, tools=tools
        ).choices[0].message

        # Append the Brain's reply to the ongoing messages
        messages.append(response)

        #get assistant reply and tool calls
        assistant_message = response.content
        tool_message = response.tool_calls

        #if assistant has a message print it out
        if assistant_message:
            print(assistant_message)
            final_text = assistant_message

        # If no tool calls, exit loop — the Brain gave a final answer
        if not tool_message:
            finished = True
            break

        # Execute every requested tool and pair each result with its tool_call_id
        for tool in tool_message:
            tool_name = tool.function.name
            tool_args = json.loads(tool.function.arguments)
            tool_id = tool.id

            if tool_name == "get_weather":
                weather = get_weather(tool_args["city"])
                messages.append(Message(role="tool", content=weather, tool_call_id=tool_id))
            else:
                messages.append(Message(role="tool", content="Tool not found.", tool_call_id=tool_id))

        steps += 1

    # Grace Call: if budget ran out, force a plain-text summary (no `tools=` passed)
    if not finished:
        messages.append(
            Message(
                role="user",
                content="You have reached the step limit. Summarize what you have so far for the user.",
            )
        )
        final_response = client.chat.completions.create(
            model=model, messages=messages
        ).choices[0].message
        messages.append(final_response)
        final_text = final_response.content
        print(final_text)

    return final_text
