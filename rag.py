import glob
import os
import numpy as np
from google import genai
from google.genai import types
from pydantic import BaseModel

from google.genai import types

client = genai.Client()  # Reads GEMINI_API_KEY from environment


class AnswerSchema(BaseModel):
    answer: str
    source_file: str
    is_supported_by_context: bool


def load_and_chunk(docs_dir: str = "docs") -> list[dict]:
    chunks = []
    for path in glob.glob(f"{docs_dir}/*.md"):
        with open(path, "r", encoding="utf-8") as f:
            # Split by double newline for clean paragraph chunks
            paragraphs = [p.strip() for p in f.read().split("\n\n") if p.strip()]
            for p in paragraphs:
                chunks.append({"source": os.path.basename(path), "text": p})
    return chunks


def embed_texts(texts: list[types.ContentUnion]) -> np.ndarray:
    res = client.models.embed_content(
        model="text-embedding-004",
        contents=texts,
    )
    return np.array([e.values for e in (res.embeddings or [])])


def retrieve(
    query: str, chunks: list[dict], chunk_vecs: np.ndarray, top_k: int = 3
) -> list[dict]:
    q_vec = embed_texts([query])[0]
    # Cosine similarity
    scores = (chunk_vecs @ q_vec) / (
        np.linalg.norm(chunk_vecs, axis=1) * np.linalg.norm(q_vec)
    )
    top_indices = np.argsort(scores)[::-1][:top_k]
    return [chunks[i] for i in top_indices]


def ask(query: str, chunks: list[dict], chunk_vecs: np.ndarray) -> AnswerSchema:
    context_items = retrieve(query, chunks, chunk_vecs)
    context_block = "\n\n".join(
        [f"[{c['source']}]: {c['text']}" for c in context_items]
    )

    prompt = f"""Answer the question using ONLY the provided context. 
If the answer is not in the context, set is_supported_by_context to false and state that you don't know.

Context:
{context_block}

Question: {query}"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=AnswerSchema,
            temperature=0.0,
        ),
    )
    if response.text is None:
        raise ValueError("The model returned an empty response")
    return AnswerSchema.model_validate_json(response.text)