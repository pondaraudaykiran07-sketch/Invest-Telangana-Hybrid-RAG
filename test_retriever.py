from src.ingest import load_documents
from src.chunking import create_chunks
from src.retriever import HybridRetriever

# Load documents
documents = load_documents("data")

# Create chunks
chunks = create_chunks(documents)

# Initialize hybrid retriever
retriever = HybridRetriever(chunks)

# Search question
question = "What is Telangana MSME Policy 2024?"

results = retriever.search(question, top_k=3)

print("Question:", question)
print("\nTop 3 Search Results:")

for i, result in enumerate(results, start=1):
    print(f"\nResult {i}:")
    print(result["text"][:300])
    print("Score:", result["score"])