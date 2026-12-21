from langchain_ollama import ChatOllama
from prompts import PLANNER_PROMPT
llm = ChatOllama(
        model="llama3.2:3b",
        temperature=0
                )

def planner_agent(task):
    prompt = PLANNER_PROMPT.invoke({"task": task})
    response = llm.invoke(prompt)
    return response.content


            
