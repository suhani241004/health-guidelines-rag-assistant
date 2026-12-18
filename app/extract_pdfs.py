
import json
from pathlib import Path
from pypdf import PdfReader

# Locate project folders
project_folder = Path(__file__).resolve().parent.parent
pdf_folder = project_folder / "data" / "pdfs"
output_file = project_folder / "data" / "extracted_pages.json"

# Find all PDF files
pdf_files = sorted(pdf_folder.glob("*.pdf"))

print(f"Found {len(pdf_files)} PDF documents.\n")

all_pages = []

# Extract text page by page
for pdf_file in pdf_files:
    reader = PdfReader(pdf_file)

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        all_pages.append({
            "source": pdf_file.name,
            "page": page_number,
            "text": text
        })

    print(f"Processed: {pdf_file.name} ({len(reader.pages)} pages)")

# Save extracted text
with open(output_file, "w", encoding="utf-8") as file:
    json.dump(all_pages, file, ensure_ascii=False, indent=2)

print(f"\nTotal pages extracted: {len(all_pages)}")
print(f"Saved extracted text to: {output_file}")
