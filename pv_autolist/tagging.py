"""Title -> tag extraction over the JSON dictionaries."""

from pv_autolist.paths import DICTS_DIR, TITLE_TAGS_PATH
import json


def add_synonym(category: str, canonical: str, synonyms: list[str]) -> None:
    """Append synonyms to a canonical entry in dicts/<category>.json.

    Creates the canonical key if missing. Skips duplicates within the entry.
    """
    path = DICTS_DIR / f"{category}.json"
    with open(path, 'r') as f:
        data = json.load(f)
    data.setdefault(canonical, [])
    for s in synonyms:
        if s not in data[canonical]:
            data[canonical].append(s)
    with open(path, 'w') as f:
        json.dump(data, f)


def find_conflict(synonym: str) -> tuple[str, str] | None:
    """Return (category, canonical) if `synonym` is already attached to some
    canonical in any of the five dicts, else None.
    """
    for category in ['brands', 'colors', 'types', 'feature', 'sizes']:
        with open(DICTS_DIR / f"{category}.json", 'r') as f:
            data = json.load(f)
        for canonical, syns in data.items():
            if synonym in syns:
                return category, canonical
    return None


def find_unknown_properties(field_values: dict) -> list[tuple[str, str]]:
    """For each (category, value-or-values) pair, return (category, value)
    for any value not known in dicts/<category>.json — neither a canonical
    nor a synonym, case-insensitively. Empty values are skipped.

    field_values keys are category filenames ('colors', 'brands', 'feature',
    'types', 'sizes'); values are str or list[str].
    """
    unknowns: list[tuple[str, str]] = []
    for category, values in field_values.items():
        if isinstance(values, str):
            values = [values]
        with open(DICTS_DIR / f"{category}.json", 'r') as f:
            data = json.load(f)
        known = set()
        for canonical, syns in data.items():
            known.add(canonical.lower())
            for s in syns:
                known.add(s.lower())
        for v in values:
            v = v.strip()
            if not v:
                continue
            if v.lower() in known:
                continue
            unknowns.append((category, v))
    return unknowns

        


def extract_tags(title: str, categories=('colors', 'brands', 'feature', 'types', 'sizes')) -> dict:
    """Pure title -> {category: canonical} lookup over the dict JSONs.

    Returns the first synonym match per category (empty string if none).
    Single-valued — for the multi-valued widget version used in the lister
    flow, see ``on_extract``.
    """
    dicts = {}
    for cat in categories:
        with open(DICTS_DIR / f"{cat}.json", 'r') as f:
            dicts[cat] = json.load(f)

    words = []
    for word in title.split():
        words.extend(word.split('/') if '/' in word else [word])

    out = {cat: '' for cat in categories}
    for word in words:
        wl = word.lower()
        for cat, data in dicts.items():
            if out[cat]:
                continue
            for canon, syns in data.items():
                if wl in syns:
                    out[cat] = canon
                    break
    return out


def on_extract(fields):
    # fields: {dict_filename: [prop_key, text_ctrl, multi]}
    dicts = {}
    for filename in ['colors', 'brands', 'feature', 'types', 'sizes']:
        with open(DICTS_DIR / f"{filename}.json", 'r') as f:
            dicts[filename] = json.load(f)

    title_ctrl = fields['Title'][1]
    words = []
    for word in title_ctrl.GetValue().split():
        words.extend(word.split('/') if '/' in word else [word])

    matches = {}
    for word in words:
        word_lower = word.lower()
        for filename, value in fields.items():
            if filename == 'Title':
                continue
            prop_key, ctrl, multi = value
            bucket = matches.setdefault(prop_key, [])
            cap = 2 if multi else 1
            if len(bucket) >= cap:
                continue
            for canon, synonyms in dicts[filename].items():
                if word_lower in synonyms and canon not in bucket:
                    bucket.append(canon)
                    break

    properties = {'title': title_ctrl.GetValue()}
    for filename, value in fields.items():
        if filename == 'Title':
            continue
        prop_key, ctrl, multi = value
        found = matches.get(prop_key, [])
        properties[prop_key] = found if multi else (found[0] if found else '')
        ctrl.SetValue('/'.join(found))

    with open(TITLE_TAGS_PATH, 'w') as f:
        json.dump(properties, f)