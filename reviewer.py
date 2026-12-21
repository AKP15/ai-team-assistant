from langchain_ollama import ChatOllama

from prompts import REVIEWER_PROMPT

llm = ChatOllama(
model="llama3.2:3b",
temperature=0
)

def reviewer_agent(result):

prompt = REVIEWER_PROMPT.invoke({
    "result": result
})

response = llm.invoke(prompt)

return response.content
