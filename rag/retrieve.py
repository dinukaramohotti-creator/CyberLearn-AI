from rag.vector_store import get_vector_store

def retrieve_documents(question):
    collection = get_vector_store()

    results = collection.query(
        query_texts=[question],
        n_results=3
    )

    return results


if __name__ == "__main__":

    question = "What is phishing?"

    results = retrieve_documents(question)

    print("\nQuestion:", question)
    print("\nRetrieved results:")

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    for index, document in enumerate(documents):

        print("\n--------------------------------")
        print("Result:", index + 1)

        metadata = metadatas[index]

        if metadata is not None:
            print("Source:", metadata.get(
                "source",
                "Source not available"
            ))
        else:
            print("Source: Not stored yet")

        print("\nContent:")
        print(document[:500])