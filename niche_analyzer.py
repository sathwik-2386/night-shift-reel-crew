def score_and_filter(trends: list[dict]) -> list[dict]:
    """Deduplicate, score and rank Reel ideas."""

    seen = set()
    scored = []

    for item in trends:
        title = item["title"].strip()

        if not title or title.lower() in seen:
            continue

        seen.add(title.lower())

        score = 80

        if any(word in title.lower()
               for word in ("ai", "free", "shortcuts", "pov")):
            score += 15

        scored.append({
            **item,
            "title": title,
            "score": score
        })

    return sorted(
        scored,
        key=lambda x: x["score"],
        reverse=True
    )[:5]
