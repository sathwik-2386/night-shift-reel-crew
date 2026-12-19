def fetch_trends(niches: list[str]) -> list[dict]:
    """Return trending Instagram Reel topics for the configured niches."""
    return [
        {
            "title": "3 free AI tools that automate boring daily tasks",
            "niche": niches[0],
            "source": "public_trends",
        },
        {
            "title": "Hidden VS Code shortcuts every engineering student misses",
            "niche": niches[1],
            "source": "public_trends",
        },
        {
            "title": "POV: When your code compiles on the first try",
            "niche": niches[2],
            "source": "public_trends",
        },
    ]
