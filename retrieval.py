from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from ..storage import load

def retrieve(query, k=5):
    chunks=load().get("chunks", [])
    if not chunks: return []
    texts=[c["text"] for c in chunks]
    try:
        m=TfidfVectorizer(stop_words="english").fit_transform(texts+[query])
        scores=cosine_similarity(m[-1], m[:-1]).flatten()
    except ValueError:
        return []
    idx=scores.argsort()[::-1][:k]
    return [{**chunks[i], "score": round(float(scores[i]),4)} for i in idx if scores[i] > 0]
