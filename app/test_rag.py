
from app.services.vector_store import similarity_search


def main():

    print("=" * 60)
    print("PRODUCT KNOWLEDGE SEMANTIC SEARCH")
    print("=" * 60)

    print("Type 'exit' to close.")

    while True:

        query = input("\nSearch query: ").strip()

        if query.lower() == "exit":
            break

        if not query:
            continue

        try:

            results = similarity_search(
                query,
                top_k=3
            )

            if not results:

                print("No knowledge documents found.")

                continue

            for index, result in enumerate(
                results,
                start=1
            ):

                print("\n" + "-" * 60)

                print(f"Result: {index}")
                print(f"Source: {result['source']}")

                print(
                    f"Similarity: "
                    f"{result['similarity']:.4f}"
                )

                print("\nContent:")

                print(result["content"])

        except Exception as error:

            print(f"Search failed: {error}")


if __name__ == "__main__":
    main()
