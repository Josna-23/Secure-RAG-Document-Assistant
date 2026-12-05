from src.llm import generate_answer
context = """
Deadlock recovery can be performed using process termination
and resource preemption.
"""
question = "How can we recover from deadlock?"
answer = generate_answer(question, context)
print("Answer:", answer)
