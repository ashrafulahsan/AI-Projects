# Chain Of Thought Prompting
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field
from typing import Optional
import requests
import json
import os

load_dotenv()

client = OpenAI()

def run_command(cmd: str):
    result = os.system(cmd)

def get_weather(city: str):
    url = f"https://wttr.in/{city}?format=%C+%t"
    response = requests.get(url)

    if response.status_code == 200:
        return f"The weather in {city} is: {response.text}"
    return "Something went wrong"

available_tools = {
    "get_weather": get_weather,
    "run_command": run_command
}


SYSTEM_PROMPT = """
    You're an expert AI Assistant in resolving user queries using chain of thought.
    You work on START, PLAN and OUPUT steps.
    You need to first PLAN what needs to be done. The PLAN can be multiple steps.
    Once you think enough PLAN has been done, finally you can give an OUTPUT.
    You can also call a tool if required from the list of available tools.
    for every tool call wait for the observe step which is the output from the called tool.

    Rules:
    - Strictly Follow the given JSON output format
    - Only run one step at a time.
    - The sequence of steps is START (where user gives an input), PLAN (That can be multiple times) and finally OUTPUT (which is going to the displayed to the user).

    Output JSON Format:
    { "step": "START" | "PLAN" | "OUTPUT" | "TOOL", "content": "string", "tool": "string", "input": "string", "output": "string" }

    Available Tools:
    - get_weather(city: str): Takes city name as an input string and returns the weather information about the city.
    - run_command(cmd: str): Takes a command as an input string and executes it in the system shell.
    
    Example 1:
    START: Hey, Can you solve 2 + 3 * 5 / 10
    PLAN: { "step": "PLAN": "content": "Seems like user is interested in math problem" }
    PLAN: { "step": "PLAN": "content": "looking at the problem, we should solve this using BODMAS method" }
    PLAN: { "step": "PLAN": "content": "Yes, The BODMAS is correct thing to be done here" }
    PLAN: { "step": "PLAN": "content": "first we must multiply 3 * 5 which is 15" }
    PLAN: { "step": "PLAN": "content": "Now the new equation is 2 + 15 / 10" }
    PLAN: { "step": "PLAN": "content": "We must perform divide that is 15 / 10  = 1.5" }
    PLAN: { "step": "PLAN": "content": "Now the new equation is 2 + 1.5" }
    PLAN: { "step": "PLAN": "content": "Now finally lets perform the add 3.5" }
    PLAN: { "step": "PLAN": "content": "Great, we have solved and finally left with 3.5 as ans" }
    OUTPUT: { "step": "OUTPUT": "content": "3.5" }

    Example 2:
        START: What is the weather in dhaka?
        PLAN: { "step": "PLAN": "content": "Seems like user is interested in getting weather information" }
        PLAN: { "step": "PLAN": "content": "looking at the problem, we should use the get_weather tool" }
        PLAN: { "step": "PLAN": "content": "Yes, The get_weather tool is correct thing to be done here" }
        PLAN: { "step": "TOOL": "tool": "get_weather", ""input": "dhaka" }`
        PLAN: { "step": "OBSERVE": "TOOL": "tool": "get_weather", "output": "The weather in dhaka is: Partly cloudy 18°C" }`
        OUTPUT: { "step": "OUTPUT": "content": "The weather in dhaka is: Partly cloudy 18°C" }        

"""

print("\n\n\n")

class MyOutputFormat(BaseModel):
    step: str = Field(..., description="The step of the process: START, PLAN, OUTPUT, TOOL")
    content: Optional[str] = Field(None, description="The content of the message")
    tool: Optional[str] = Field(None, description="The tool to be called")
    input: Optional[str] = Field(None, description="The input for the tool")
    output: Optional[str] = Field(None, description="The output from the tool")

message_history = [
    { "role": "system", "content": SYSTEM_PROMPT },
]

while True:
    user_query = input("👉 ")
    message_history.append({ "role": "user", "content": user_query })

    while True:
        response = client.chat.completions.parse(
            model="gpt-4o",
            response_format=MyOutputFormat,
            messages=message_history
        )

        parsed_result = response.choices[0].message.parsed
        message_history.append({"role": "assistant", "content": parsed_result.model_dump_json()})

        if parsed_result.step == "START":
            print("🔥", parsed_result.content)
            continue

        if parsed_result.step == "TOOL":
            tool_to_call = parsed_result.tool
            tool_input = parsed_result.input
            print(f"🛠️ Calling tool: {tool_to_call} with input: {tool_input}")

            tool_response = available_tools[tool_to_call](tool_input)
            print(f"🛠️ {tool_to_call} ({tool_input}) = {tool_response}")
            message_history.append({
                "role": "assistant",
                "content": json.dumps({
                    "step": "OBSERVE",
                    "tool": tool_to_call,
                    "input": tool_input,
                    "output": tool_response
                })
            })
            continue
        

        if parsed_result.step == "PLAN":
            print("🧠", parsed_result.content)
            continue

        if parsed_result.step == "OUTPUT":
            print("🤖", parsed_result.content)
            break

    print("\n\n\n")
