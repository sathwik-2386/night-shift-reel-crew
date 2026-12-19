from pathlib import Path
from datetime import datetime


def write_morning_report(scripts: list[dict]) -> str:
    """Generate a Markdown report of Reel ideas and scripts."""

    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)

    filename = datetime.now().strftime(
        "morning_report_%Y%m%d_%H%M%S.md"
    )

    report_path = reports_dir / filename

    lines = [
        "# Instagram Reels Morning Report",
        "",
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        f"Total Reel ideas: {len(scripts)}",
        ""
    ]

    for index, script in enumerate(scripts, 1):
        lines.extend([
            f"## {index}. {script['title']}",
            f"**Niche:** {script['niche']}",
            f"**Score:** {script['score']}",
            "",
            f"**Hook:** {script['hook']}",
            "",
            f"**Pacing:** {script['pacing']}",
            "",
            f"**Caption:** {script['caption']}",
            "",
            f"**Hashtags:** {script['hashtags']}",
            "",
            "---",
            ""
        ])

    report_path.write_text(
        "\n".join(lines),
        encoding="utf-8"
    )

    return str(report_path)
