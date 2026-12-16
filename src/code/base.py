#using qwen3:8b 
#no need for api key since local, uses endpoint http://localhost:11434

import ollama
from pathlib import Path

def read_file(path: str) -> str:
    '''Read a text file and return its contents.'''
    return Path(path).read_text(encoding="utf-8")



messages = [{"role": "user", "content": f"what does base.py do? USe your tool!!!!"}] #telling it to use tool gives error. prolly issue with file path

response = ollama.chat(
                        model="qwen3:8b",
                        messages=messages,
                        tools=[read_file],
                        think=False
                        )

messages.append(response.message)

if not response.message.tool_calls:
    print("No tool call made:", response.message.content)

for call in response.message.tool_calls or []:
    if call.function.name == "read_file":
        result = read_file(**call.function.arguments)
        messages.append({"role": "tool", "tool_name": "read_file", "content": result})

final = ollama.chat(model="qwen3:8b", messages=messages, think=False)
print(final.message.content)