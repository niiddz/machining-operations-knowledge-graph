def safe_update_set(target_set, items):
    for item in items:
        if isinstance(item, dict):
            item = " ".join(str(v) for v in item.values())
        target_set.add(str(item))


def merge_parameters(existing, new_data, normalize_key):
    for k, v in new_data.items():
        if not v:
            continue

        norm_k = normalize_key(k)

        if norm_k not in existing:
            existing[norm_k] = set()

        existing[norm_k].add(str(v))