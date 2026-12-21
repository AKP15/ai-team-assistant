from langchain_ollama import ChatOllama

from prompts import WORKER_PROMPT

llm = ChatOllama(
model="llama3.2:3b",
temperature=0
)

def worker_agent(plan):
    prompt = WORKER_PROMPT.invoke({
        "plan": plan
    })
    response = llm.invoke(prompt)
    return response.content
