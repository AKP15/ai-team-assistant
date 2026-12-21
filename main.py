from planner import planner_agent
from worker import worker_agent
from reviewer import reviewer_agent

def main():

task = input("Enter your task: ")

print("\n[1] Planner Agent")
plan = planner_agent(task)
print(plan)

print("\n[2] Worker Agent")
result = worker_agent(plan)
print(result)

print("\n[3] Reviewer Agent")
review = reviewer_agent(result)
print(review)

if name == "main":
    main()
