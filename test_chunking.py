from src.ingest import load_documents
from src.chunking import create_chunks

# Step 1: Load documents
documents = load_documents("data")

# Step 2: Create chunks
chunks = create_chunks(documents)

# Step 3: Display results
print("Total documents:", len(documents))
print("Total chunks created:", len(chunks))

for i, chunk in enumerate(chunks[:3], start=1):
    print(f"\nChunk {i}:")
    print(chunk["text"][:200])