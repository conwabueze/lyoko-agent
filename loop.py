import uuid
from dotenv import load_dotenv #access env variables
from openai import OpenAI #trigger LLM
from typing import Literal #force JSON schema options
from pydantic import BaseModel #force JSON schema structure
from tools import *
import json

#load .env file to access environment variables
load_dotenv() 

#init the OpenAI client to communicate with the LLM
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

#define the message structure for type safety and format compliance
class Message(BaseModel):
    role: Literal["user", "system", "assistant", "tool"]  #restrict allowed roles
    content: str #restrict content to strings
    tool_call_id: str | None = None #optional tool call id

msg = Message(
    role="user",
    content="What's the weather in NYC and Tokyo?"
)

messages = [msg]

MAX_STEP = 5
steps = 0
finished = False

while steps < MAX_STEP:
    #send model the message and request tools and get back response
    response = client.chat.completions.create(model="gemma4:latest", messages=messages, tools=tools).choices[0].message
    #append the response to the on going messages
    messages.append(response)
    #isolate assistant message and tool call message
    assistant_message = response.content
    tool_message = response.tool_calls

    #print assistant message if exists
    if assistant_message:
        print(assistant_message)

    #if no tool calls, break loop. We can assume that the agent has provided a final answer
    if not tool_message:
        finished = True
        break

    #if there are tool calls, call them
    for tool in tool_message:
        #get name, args, and id
        tool_name = tool.function.name
        tool_args = json.loads(tool.function.arguments)
        tool_id = tool.id

        #conditional checking for which tool to call and executing it. If tool is hallucinated, send tool not found.
        if tool_name == "get_weather":
            weather = get_weather(tool_args["city"])
            messages.append(Message(role="tool", content=weather, tool_call_id=tool_id))
        else:
            messages.append(Message(role="tool", content="Tool not found.", tool_call_id=tool_id))
    steps += 1
    
if not finished:
    messages.append(Message(role="user", content="You have reached the step limit. Summarize what you have so far for the user."))
    final_response = client.chat.completions.create(model="gemma4:latest", messages=messages).choices[0].message.content
    messages.append(final_response)
    print(final_response)
