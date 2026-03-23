import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer
import google.generativeai as genai
import gradio as gr
import os

# 🔑 Gemini API Key (recommended via env variable)
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

llm = genai.GenerativeModel("gemini-2.5-flash")

# 📚 Load index
index = faiss.read_index("index.faiss")

with open("chunks.pkl", "rb") as f:
    chunks, metadata = pickle.load(f)

embed_model = SentenceTransformer('all-MiniLM-L6-v2')


def academic_tutor(message, history):

    if not message.strip():
        return "Please enter a question."

    try:
        q_emb = embed_model.encode([message])
        D, I = index.search(np.array(q_emb), 5)

        context = []
        sources = []

        for idx in I[0]:
            context.append(chunks[idx])
            src = metadata[idx]
            sources.append(f"{src['source']} (Page {src['page']})")

        context_text = "\n".join(context)

        prompt = f"""
You are an academic tutor.
Answer ONLY using the context below.
If answer is not present, say:
"Not found in academic knowledge base."

Context:
{context_text}

Question:
{message}
"""

        response = llm.generate_content(prompt)

        answer = response.text.strip()
        sources_text = "\n".join(set(sources))

        return f"{answer}\n\n📚 Sources:\n{sources_text}"

    except Exception as e:
        return f"⚠️ Error: {str(e)}"


demo = gr.ChatInterface(
    fn=academic_tutor,
    title="🎓 AI Academic Tutor (RAG)",
    description="Ask academic questions based on your documents."
)

demo.launch()