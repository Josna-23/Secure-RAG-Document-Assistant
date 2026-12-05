import chromadb


def store_embeddings(chunks, embeddings):

    client = chromadb.PersistentClient(
        path="data/chroma_db"
    )

    collection = client.get_or_create_collection(
        name="os_documents"
    )

    for i in range(len(chunks)):

        collection.upsert(
            ids=[str(i)],
            documents=[chunks[i]],
            embeddings=[embeddings[i].tolist()],
            metadatas=[{"source": "uploaded.pdf"}]
        )

    print("Embeddings stored successfully!")