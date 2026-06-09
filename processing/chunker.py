# def chunk_text(text, size=200):
#     words = text.split()
#     return [" ".join(words[i:i+size]) for i in range(0, len(words), size)]


import re


# =========================================================
#  SENTENCE SPLITTER
# =========================================================

def split_sentences(text):

    sentences = re.split(

        r'(?<=[.!?])\s+',

        text

    )

    return [s.strip() for s in sentences if s.strip()]


# =========================================================
#  SMART CHUNKER
# =========================================================

def chunk_text(

    text,

    size=300,

    overlap=60

):

    sentences = split_sentences(text)

    chunks = []

    current_chunk = []

    current_length = 0

    for sentence in sentences:

        sentence_words = sentence.split()

        sentence_length = len(sentence_words)

        # =========================================================
        #  LARGE SENTENCE HANDLING
        # =========================================================

        if sentence_length > size:

            # SPLIT VERY LARGE SENTENCE
            for i in range(

                0,

                sentence_length,

                size

            ):

                piece = " ".join(

                    sentence_words[i:i + size]

                )

                chunks.append(piece)

            continue

        # =========================================================
        #  ADD TO CURRENT CHUNK
        # =========================================================

        if current_length + sentence_length <= size:

            current_chunk.append(sentence)

            current_length += sentence_length

        else:

            # =========================================================
            #  SAVE CHUNK
            # =========================================================

            chunk = " ".join(current_chunk)

            chunks.append(chunk)

            # =========================================================
            #  CREATE OVERLAP
            # =========================================================

            overlap_words = chunk.split()[-overlap:]

            overlap_text = " ".join(overlap_words)

            current_chunk = [

                overlap_text,

                sentence

            ]

            current_length = (

                len(overlap_words)

                + sentence_length

            )

    # =========================================================
    #  FINAL CHUNK
    # =========================================================

    if current_chunk:

        chunks.append(

            " ".join(current_chunk)

        )

    # =========================================================
    #  REMOVE SMALL / BAD CHUNKS
    # =========================================================

    cleaned_chunks = []

    for chunk in chunks:

        if len(chunk.split()) >= 40:

            cleaned_chunks.append(chunk)

    print(f"\n FINAL CHUNK COUNT: {len(cleaned_chunks)}")

    return cleaned_chunks