import chromadb


def get_vector_store():
    client = chromadb.PersistentClient(
        path="chroma_db"
    )

    collection = client.get_or_create_collection(
        name="cybersecurity_documents"
    )

    return collection


if __name__ == "__main__":
    collection = get_vector_store()
    print("Vector store is working.")
    print("Collection name:", collection.name)