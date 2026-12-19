def generate_scripts(top_ideas: list[dict]) -> list[dict]:
    """Generate a 2-second hook, pacing cues, caption, and hashtags."""
    scripts = []
    for idea in top_ideas:
        scripts.append(
            {
                "title": idea["title"],
                "niche": idea["niche"],
                "score": idea["score"],
                "hook": f"Stop scrolling—here's {idea['title'].lower()}.",
                "pacing": "Change visual or text overlay every 2–3 seconds.",
                "caption": f"{idea['title']} Save this for later!",
                "hashtags": "#reels #trending #tech #creators",
            }
        )
    return scripts
