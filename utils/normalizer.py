def normalize_key(key):
    key = key.lower().strip()
    key = key.replace("_", " ")

    mapping = {
        "cutting velocity": "cutting speed",
        "speed of cutting": "cutting speed",
        "feed": "feed rate",
        "feed per tooth": "feed rate",
        "doc": "depth of cut",
        "spindle rpm": "spindle speed"
    }

    return mapping.get(key, key)