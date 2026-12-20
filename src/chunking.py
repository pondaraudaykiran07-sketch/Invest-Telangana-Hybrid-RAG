
def create_chunks(documents, chunk_size=500, overlap=100):
    """
    Split extracted documents into smaller text chunks.
    """

    chunks = []

    for document in documents:

        text = document["text"]

        start = 0

        while start < len(text):

            end = start + chunk_size

            chunk_text = text[start:end]

            if chunk_text.strip():

                chunks.append({
                    "source": document["source"],
                    "page": document["page"],
                    "text": chunk_text
                })

            start += chunk_size - overlap

    return chunks
