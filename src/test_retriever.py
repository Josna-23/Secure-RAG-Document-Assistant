from src.retriever import search_documents

question = "How can we recover from deadlock?"

documents, distances, ids, filenames = search_documents(question)

for i in range(len(documents)):

    print("\nResult:", i + 1)
    print("Filename:", filenames[i])
    print("Chunk ID:", ids[i])
    print("Distance:", distances[i])
    print("Content:", documents[i])