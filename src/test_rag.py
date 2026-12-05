from src.rag_pipeline import ask_question

question = "How can we recover from deadlock?"

answer, sources = ask_question(question)

print("\nQuestion:", question)

print("\nAnswer:", answer)

print("\nSources:")

for source in sources:

    print("\nFilename:", source["filename"])
    print("Chunk ID:", source["chunk_id"])
    print("Distance:", round(source["distance"], 4))