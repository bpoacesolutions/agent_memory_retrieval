from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Simulated past "memory"
memory = [
    "User likes Italian food",
    "User goes to the gym regularly",
    "User enjoys watching movies",
    "User often eats pizza on weekends",
    "User prefers quick meals"
]

# Current user question
query = "What should I eat tonight?"

# Embed memory and query
memory_embeddings = model.encode(memory)
query_embedding = model.encode([query])

# Compute similarity
scores = cosine_similarity(query_embedding, memory_embeddings)[0]

# Get top 2 relevant memories
top_k = 2
top_indices = scores.argsort()[-top_k:][::-1]

print("Query:", query)
print("\nRelevant memory:")

for idx in top_indices:
    print(f"- {memory[idx]} (score: {scores[idx]:.3f})")