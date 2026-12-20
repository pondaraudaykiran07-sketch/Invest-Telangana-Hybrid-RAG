
from src.ingest import load_documents

documents = load_documents("data")

print("Total documents loaded:", len(documents))

for document in documents:
    print("\nFile:", document["source"])
    print("Text preview:")
    print(document["text"][:300])
