import re
from collections import defaultdict

def clean_text(data):
    data = data.lower()
    data = re.sub(r'[^a-zA-Z0-9\s\n]', ' ', data)
    return data


def repetition_with_lines(data):

    lines = data.split("\n")
    word_map = defaultdict(lambda: {"count": 0, "lines": set()})

    for i, line in enumerate(lines, start=1):
        for w in line.split():
            word_map[w]["count"] += 1
            word_map[w]["lines"].add(i)

    result = {}

    for word, info in word_map.items():
        if info["count"] > 2:
            result[word] = {
                "count": info["count"],
                "lines": sorted(info["lines"])
            }

    return result


def extract_name(text):

    lines = text.strip().split("\n")

    for line in lines[:5]:
        line = line.strip()

        if not line:
            continue

        if "@" in line or any(char.isdigit() for char in line):
            continue

        words = line.split()

        if 1 < len(words) <= 4:
            return line

    return "Unknown Candidate"