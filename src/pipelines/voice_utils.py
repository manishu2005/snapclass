
import numpy as np


def normalize_embedding(emb):
    emb = np.asarray(emb, dtype=np.float32).flatten()
    norm = np.linalg.norm(emb)

    if norm == 0:
        return emb

    return emb / norm


def identify_speaker(new_embedding, candidates_dict, threshold=0.65):
    if new_embedding is None or not candidates_dict:
        return None, 0.0

    new_embedding = normalize_embedding(new_embedding)

    best_sid = None
    best_score = -1.0

    for sid, stored_embedding in candidates_dict.items():
        if stored_embedding is not None and len(stored_embedding) > 0:
            stored_embedding = normalize_embedding(stored_embedding)

            similarity = float(np.dot(new_embedding, stored_embedding))

            if similarity > best_score:
                best_score = similarity
                best_sid = sid

    if best_score >= threshold:
        return best_sid, best_score

    return None, best_score
