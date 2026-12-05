
import os
import voyageai
from dotenv import load_dotenv

# 1. Load API key
load_dotenv()

client = voyageai.Client(
    api_key=os.getenv("VOYAGE_API")
)

# 2. Documents
documents = [
    "Python is a programming language.",
    "Machine learning is a branch of AI.",
    "Python is used for data science.",
    "Deep learning uses neural networks.",
    "Python is easy to learn."
]

# 3. User query
query = "What is Python used for?"

# 4. Reranking
result = client.rerank(
    query=query,
    documents=documents,
    model="rerank-3",
    top_k=2
)

# 5. Print ranked documents
for rank, r in enumerate(result.results, start=1):

    print("Rank:", rank)
    print("Score:", round(r.relevance_score, 3))
    print("Text:", documents[r.index])
    print("-------------------")
