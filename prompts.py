from langchain_core.prompts import ChatPromptTemplate


PLANNER_PROMPT = ChatPromptTemplate.from_template("""
    You are a task planner.
    Break the user's task into simple steps.
    Task:
    {task}
    Provide a clear step-by-step plan.
                                                  """)

WORKER_PROMPT = ChatPromptTemplate.from_template("""
    You are an AI worker.
    Execute the given plan.
    Plan:
    {plan}
    Provide the result clearly.
""")

REVIEWER_PROMPT = ChatPromptTemplate.from_template("""
    You are an AI reviewer.
    Review the worker's result.
    Check:
    1. Correctness
    2. Completeness
    3. Quality
    Point out any problems and suggest improvements.
    Result:
    {result}
    Provide your review:
""")

