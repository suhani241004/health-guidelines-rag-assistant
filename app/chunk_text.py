
import json
from pathlib import Path

# Locate project folders
project_folder = Path(__file__).resolve().parent.parent
input_file = project_folder / "data" / "extracted_pages.json"
output_file = project_folder / "data" / "chunks.json"

# Chunking settings
CHUNK_SIZE = 1500
CHUNK_OVERLAP = 250

# Load extracted pages
with open(input_file, "r", encoding="utf-8") as file:
    pages = json.load(file)

all_chunks = []

# Process each page
for page_data in pages:
    text = page_data["text"]

    # Clean extra whitespace
    text = " ".join(text.split())

    # Skip empty pages
    if not text:
        continue

    start = 0
    chunk_number = 1

    # Divide page text into chunks
    while start < len(text):
        end = start + CHUNK_SIZE
        chunk_text = text[start:end]

        all_chunks.append({
            "source": page_data["source"],
            "page": page_data["page"],
            "chunk_id": chunk_number,
            "text": chunk_text
        })

        chunk_number += 1
        start += CHUNK_SIZE - CHUNK_OVERLAP

# Save all chunks
with open(output_file, "w", encoding="utf-8") as file:
    json.dump(all_chunks, file, ensure_ascii=False, indent=2)

print(f"Total pages processed: {len(pages)}")
print(f"Total chunks created: {len(all_chunks)}")
print(f"Saved chunks to: {output_file}")
