from src.llm import generate_answer

context = """
Deadlock recovery can be performed using process termination.

There are two methods:
1. Abort all deadlocked processes.
2. Abort one process at a time.
"""

question = "What are the two methods of deadlock recovery?"

answer = generate_answer(question, context)

print("Answer:", answer)