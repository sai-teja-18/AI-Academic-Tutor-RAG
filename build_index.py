import os
import fitz
import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer

PDF_FOLDER = "data/pdfs"

model = SentenceTransformer('all-MiniLM-L6-v2')

chunks = []
metadata = []

# ---------- Extract text ----------
for file in os.listdir(PDF_FOLDER):
    if file.endswith(".pdf"):
        path = os.path.join(PDF_FOLDER, file)
        doc = fitz.open(path)

        for page_num, page in enumerate(doc):
            text = page.get_text()

            # simple chunking
            for i in range(0, len(text), 800):
                chunk = text[i:i+800]

                if chunk.strip():
                    chunks.append(chunk)
                    metadata.append({
                        "source": file,
                        "page": page_num + 1
                    })

print("Total chunks:", len(chunks))

# ---------- Create embeddings ----------
embeddings = model.encode(chunks)

# ---------- FAISS index ----------
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))

# ---------- Save ----------
faiss.write_index(index, "index.faiss")

with open("chunks.pkl", "wb") as f:
    pickle.dump((chunks, metadata), f)

print("Index built successfully!")