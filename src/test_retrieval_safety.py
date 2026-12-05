from src.rag_pipeline import ask_question

questions = [
    "How can we recover from deadlock?",
    "Explain photosynthesis in plants."
]

for question in questions:

    answer, sources = ask_question(question)

    print("\nQuestion:", question)
    print("Answer:", answer)
    print("Sources found:", len(sources))