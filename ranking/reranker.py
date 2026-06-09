# from embedding.embedder import get_embedding
# from embedding.similarity import cosine_similarity
# from ranking.scorer import score_chunk

# def get_top_chunks(chunks, query, top_k=5):
#     query_emb = get_embedding(query)
#     scored = []

#     for chunk in chunks:
#         chunk_emb = get_embedding(chunk)
#         sim = cosine_similarity(query_emb, chunk_emb)
#         final_score = score_chunk(chunk, sim)
#         scored.append((chunk, final_score))

#     scored.sort(key=lambda x: x[1], reverse=True)

#     return [chunk for chunk, _ in scored[:top_k]]

from embedding.embedder import get_embedding
from embedding.similarity import cosine_similarity
from ranking.scorer import score_chunk


# =========================================================
#  MACHINING KEYWORDS BOOST
# =========================================================

MACHINING_KEYWORDS = [

    "cutting speed",
    "feed rate",
    "rpm",
    "spindle speed",
    "depth of cut",
    "surface finish",
    "surface roughness",
    "coolant",
    "tool",
    "insert",
    "carbide",
    "end mill",
    "face mill",
    "drill",
    "tolerance",
    "gd&t",
    "machining",
    "cnc",
    "manufacturing",
    "m/min",
    "mm/rev",
    "mm/tooth"

]


# =========================================================
#  TECHNICAL KEYWORD BOOST
# =========================================================

def keyword_boost(chunk):

    chunk_lower = chunk.lower()

    score = 0

    for keyword in MACHINING_KEYWORDS:

        if keyword in chunk_lower:

            score += 0.15

    return score


# =========================================================
#  QUALITY BOOST
# =========================================================

def quality_boost(chunk):

    words = len(chunk.split())

    #  PREFER INFORMATIVE CHUNKS
    if 80 <= words <= 400:
        return 0.25

    return 0


# =========================================================
# MAIN RERANKER
# =========================================================

def get_top_chunks(chunks, query, top_k=8):

    print("\n RERANKING CHUNKS...")

    query_emb = get_embedding(query)

    scored = []

    for idx, chunk in enumerate(chunks):

        try:

            # =========================================================
            #  EMBEDDINGS
            # =========================================================

            chunk_emb = get_embedding(chunk)

            semantic_score = cosine_similarity(
                query_emb,
                chunk_emb
            )

            # =========================================================
            #  EXISTING SCORE
            # ========================================================

            base_score = score_chunk(
                chunk,
                semantic_score
            )

            # =========================================================
            #  EXTRA BOOSTS
            # =========================================================

            tech_boost = keyword_boost(chunk)

            q_boost = quality_boost(chunk)

            final_score = (

                base_score
                + tech_boost
                + q_boost

            )

            scored.append((chunk, final_score))

        except Exception as e:

            print(f" Chunk scoring failed: {e}")

    # =========================================================
    #  SORT BY SCORE
    # =========================================================

    scored.sort(

        key=lambda x: x[1],

        reverse=True

    )

    # =========================================================
    #  DEBUGGING
    # =========================================================

    print(f"\n TOTAL RANKED CHUNKS: {len(scored)}")

    top_chunks = [chunk for chunk, _ in scored[:top_k]]

    print(f" RETURNING TOP {len(top_chunks)} CHUNKS")

    return top_chunks