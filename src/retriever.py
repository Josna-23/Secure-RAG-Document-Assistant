import chromadb
from sentence_transformers import SentenceTransformer

MAX_DISTANCE = 1.5


def search_documents(question):

    model = SentenceTransformer("all-MiniLM-L6-v2")

    client = chromadb.PersistentClient(
        path="data/chroma_db"
    )

    collection = client.get_collection(
        name="os_documents"
    )

    question_embedding = model.encode(question)

    results = collection.query(
        query_embeddings=[question_embedding.tolist()],
        n_results=3
    )

    documents = results["documents"][0]
    distances = results["distances"][0]
    ids = results["ids"][0]
    metadatas = results["metadatas"][0]

    filtered_documents = []
    filtered_distances = []
    filtered_ids = []
    filtered_sources = []

    for i in range(len(documents)):

        if distances[i] <= MAX_DISTANCE:

            filtered_documents.append(documents[i])
            filtered_distances.append(distances[i])
            filtered_ids.append(ids[i])

            # Handle old chunks that have no metadata
            if metadatas[i] is None:
                filtered_sources.append("uploaded.pdf")
            else:
                source = metadatas[i].get(
                    "source",
                    "uploaded.pdf"
                )
                filtered_sources.append(source)

    return (
        filtered_documents,
        filtered_distances,
        filtered_ids,
        filtered_sources
    )