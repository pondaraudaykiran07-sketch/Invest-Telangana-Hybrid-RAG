
import re
import math
from collections import Counter


class HybridRetriever:

    def __init__(self, chunks):
        self.chunks = chunks
        self.documents = [
            self.tokenize(chunk["text"]) for chunk in chunks
        ]

        self.total_docs = len(self.documents)

        if not self.total_docs:
            return

        self.avg_length = (
            sum(len(doc) for doc in self.documents)
            / self.total_docs
        )

        self.doc_frequency = Counter()

        for doc in self.documents:
            for word in set(doc):
                self.doc_frequency[word] += 1

        self.idf = {}

        for word, frequency in self.doc_frequency.items():
            self.idf[word] = math.log(
                1 + (self.total_docs - frequency + 0.5)
                / (frequency + 0.5)
            )

    def tokenize(self, text):
        return re.findall(r"\b\w+\b", text.lower())

    def search(self, query, top_k=5):

        if not self.chunks:
            return []

        query_words = self.tokenize(query)
        bm25_scores = []
        tfidf_scores = []

        # Calculate BM25 and TF-IDF scores
        for doc in self.documents:

            word_counts = Counter(doc)
            doc_length = len(doc)

            bm25_score = 0.0
            tfidf_score = 0.0

            for word in query_words:

                frequency = word_counts[word]

                if frequency:
                    idf = self.idf.get(word, 0)

                    k1 = 1.5
                    b = 0.75

                    denominator = frequency + k1 * (
                        1 - b + b * doc_length
                        / max(self.avg_length, 1)
                    )

                    bm25_score += idf * (
                        frequency * (k1 + 1)
                        / denominator
                    )

                    tf = frequency / max(doc_length, 1)
                    tfidf_score += idf * tf

            bm25_scores.append(bm25_score)
            tfidf_scores.append(tfidf_score)

        # Normalize scores
        bm25_max = max(bm25_scores) or 1
        tfidf_max = max(tfidf_scores) or 1

        results = []

        for index, chunk in enumerate(self.chunks):

            bm25 = bm25_scores[index] / bm25_max
            tfidf = tfidf_scores[index] / tfidf_max

            final_score = 0.5 * bm25 + 0.5 * tfidf

            result = chunk.copy()
            result["score"] = final_score
            results.append(result)

        results.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        return results[:top_k]
