
import json
from pathlib import Path
from sentence_transformers import SentenceTransformer

# Locate project folders
project_folder = Path(__file__).resolve().parent.parent
input_file = project_folder / "data" / "chunks.json"
output_file = project_folder / "data" / "embedded_chunks.json"

# Load our text chunks
with open(input_file, "r", encoding="utf-8") as file:
    chunks = json.load(file)

print(f"Loaded {len(chunks)} text chunks.")

# Load the embedding model
print("Loading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

# Extract text from each chunk
texts = [chunk["text"] for chunk in chunks]

# Convert text into numerical vectors
print("Generating embeddings...")
embeddings = model.encode(
    texts,
    show_progress_bar=True,
    batch_size=32
)

# Attach embeddings to their original chunks
for chunk, embedding in zip(chunks, embeddings):
    chunk["embedding"] = embedding.tolist()

# Save embedded chunks
with open(output_file, "w", encoding="utf-8") as file:
    json.dump(chunks, file, ensure_ascii=False)

print(f"\nTotal embeddings created: {len(embeddings)}")
print(f"Vector dimensions: {len(embeddings[0])}")
print(f"Saved embedded chunks to: {output_file}")
