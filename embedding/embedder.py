# from config import embedding_model

# def get_embedding(text):
#     return embedding_model.encode(text)

from config import embedding_model
import numpy as np


# =========================================================
# EMBEDDING CACHE
# =========================================================

embedding_cache = {}


# =========================================================
#  GET EMBEDDING
# =========================================================

def get_embedding(text):

    try:

        #  CLEAN INPUT
        text = str(text).strip()

        if not text:
            return np.zeros(384)

        #  CACHE CHECK
        if text in embedding_cache:

            return embedding_cache[text]

        #  GENERATE EMBEDDING
        embedding = embedding_model.encode(

            text,

            normalize_embeddings=True

        )

        #  STORE CACHE
        embedding_cache[text] = embedding

        return embedding

    except Exception as e:

        print(" Embedding Error:", e)

        return np.zeros(384)