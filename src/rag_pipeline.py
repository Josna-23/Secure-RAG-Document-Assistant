from src.retriever import search_documents
from src.llm import generate_answer


def ask_question(question):

    retrieved_chunks, distances, ids, filenames = search_documents(question)

    # Check whether relevant information was found
    if not retrieved_chunks:

        return (
            "The provided document does not contain sufficiently relevant information.",
            []
        )

    # Combine retrieved chunks into context
    context = "\n\n".join(retrieved_chunks)

    # Generate answer using the LLM
    answer = generate_answer(question, context)

    # Prepare source information
    sources = []

    for i in range(len(retrieved_chunks)):

        sources.append({
            "chunk_id": ids[i],
            "filename": filenames[i],
            "text": retrieved_chunks[i],
            "distance": distances[i]
        })

    return answer, sources