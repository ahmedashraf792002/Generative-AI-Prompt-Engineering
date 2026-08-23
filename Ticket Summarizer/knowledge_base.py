"""
Small in-memory knowledge base of company policy docs, used for RAG.

Real support teams have a KB of dozens/hundreds of articles. This is a
deliberately small stand-in (5 short policies) so the RAG behavior is easy
to verify by eye: ask about something covered here and the reply should
quote it; ask about something NOT covered and the app should say so
instead of inventing a policy.
"""

import numpy as np
from sentence_transformers import SentenceTransformer

KB_ARTICLES = [
    {
        "id": "refund_policy",
        "title": "Refund Policy",
        "content": (
            "Customers can request a full refund within 30 days of purchase "
            "if the item is unused and in its original packaging. Refunds "
            "are processed within 5-7 business days to the original payment "
            "method. Digital products are non-refundable once downloaded, "
            "except in cases of a confirmed defect."
        ),
    },
    {
        "id": "shipping_policy",
        "title": "Shipping Policy",
        "content": (
            "Standard shipping takes 5-8 business days and is free on orders "
            "over $50. Express shipping (2-3 business days) costs $12.99. "
            "We ship to the US, Canada, and the EU. If a package is delayed "
            "more than 3 days past the estimated delivery window, customers "
            "are eligible for a shipping fee refund upon request."
        ),
    },
    {
        "id": "account_password_reset",
        "title": "Account & Password Reset",
        "content": (
            "Customers can reset their password from the login page using "
            "'Forgot Password' - a reset link is emailed and expires after "
            "1 hour. If a customer no longer has access to their registered "
            "email, they must verify their identity via order number and "
            "billing zip code before support can manually update the email "
            "on file."
        ),
    },
    {
        "id": "subscription_cancellation",
        "title": "Subscription Cancellation",
        "content": (
            "Subscriptions can be cancelled anytime from Account Settings > "
            "Billing, effective at the end of the current billing period - "
            "no partial refunds are given for the remaining days. "
            "Customers can also switch plans (upgrade/downgrade) at any "
            "time; downgrades take effect at the next billing cycle."
        ),
    },
    {
        "id": "warranty_policy",
        "title": "Warranty Policy",
        "content": (
            "All physical products include a 1-year limited warranty "
            "covering manufacturing defects, not accidental damage or "
            "normal wear. Warranty claims require proof of purchase and "
            "photos of the defect. Approved claims result in a free repair "
            "or replacement, customer's choice, shipped at no cost."
        ),
    },
]

_embedder = None
_kb_embeddings = None


def _get_embedder():
    global _embedder
    if _embedder is None:
        _embedder = SentenceTransformer("all-MiniLM-L6-v2")
    return _embedder


def _get_kb_embeddings():
    global _kb_embeddings
    if _kb_embeddings is None:
        embedder = _get_embedder()
        texts = [f"{a['title']}: {a['content']}" for a in KB_ARTICLES]
        _kb_embeddings = embedder.encode(texts, normalize_embeddings=True)
    return _kb_embeddings


def retrieve(query: str, k: int = 2, min_similarity: float = 0.25):
    """
    Returns the top-k KB articles most similar to the query, along with
    their similarity scores. Articles below min_similarity are dropped -
    this is what lets the app say "nothing relevant found" instead of
    forcing in a loosely-related policy just because it's the closest of
    a bad set of options.
    """
    embedder = _get_embedder()
    kb_embeddings = _get_kb_embeddings()

    query_embedding = embedder.encode([query], normalize_embeddings=True)[0]
    similarities = kb_embeddings @ query_embedding  # cosine sim, vectors are normalized

    ranked_indices = np.argsort(similarities)[::-1][:k]
    results = []
    for idx in ranked_indices:
        score = float(similarities[idx])
        if score >= min_similarity:
            results.append({**KB_ARTICLES[idx], "similarity": round(score, 3)})
    return results
