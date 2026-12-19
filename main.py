
import os
import json
import time
import logging

from trend_scout import fetch_trends
from niche_analyzer import score_and_filter
from script_writer import generate_scripts
from report_generator import write_morning_report


# ==========================================
# NIGHT SHIFT REEL CREW CONFIGURATION
# ==========================================

NICHES = [
    "AI tools & automation",
    "student tech hacks",
    "pop culture memes"
]

TOTAL_HOURS = 6
INTERVAL_SECONDS = 3600

STATE_FILE = "automation_state.json"
LOG_FILE = "night_shift.log"


# ==========================================
# LOGGING SYSTEM
# ==========================================

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def log_event(message):
    print(message)
    logging.info(message)


# ==========================================
# PROGRESS MANAGEMENT
# ==========================================

def load_state():
    if not os.path.exists(STATE_FILE):
        return 0, {}

    try:
        with open(STATE_FILE, "r", encoding="utf-8") as file:
            state = json.load(file)

        return state.get("step", 0), state.get("data", {})

    except (json.JSONDecodeError, OSError):
        log_event("Could not read saved state. Starting fresh.")
        return 0, {}


def save_state(step, data):
    temporary_file = STATE_FILE + ".tmp"

    with open(temporary_file, "w", encoding="utf-8") as file:
        json.dump(
            {"step": step, "data": data},
            file,
            indent=4
        )

    os.replace(temporary_file, STATE_FILE)


def clear_state():
    if os.path.exists(STATE_FILE):
        os.remove(STATE_FILE)


# ==========================================
# AUTOMATION CYCLE
# ==========================================

def run_cycle():

    step, data = load_state()

    if step > 0:
        log_event(f"Resuming automation from step {step + 1} of 4")
    else:
        log_event("Starting Instagram Reels trend research")

    # STEP 1: TREND RESEARCH
    if step < 1:

        trends = fetch_trends(NICHES)

        if trends is None:
            raise RuntimeError("Trend research returned no result")

        data["trends"] = trends

        save_state(1, data)

        log_event(f"Collected {len(trends)} trending topics")

    # STEP 2: NICHE ANALYSIS
    if step < 2:

        top_ideas = score_and_filter(data["trends"])

        if top_ideas is None:
            raise RuntimeError("Niche analysis returned no result")

        data["top_ideas"] = top_ideas

        save_state(2, data)

        log_event(f"Selected {len(top_ideas)} Reel ideas")

    # STEP 3: SCRIPT GENERATION
    if step < 3:

        scripts = generate_scripts(data["top_ideas"])

        if scripts is None:
            raise RuntimeError("Script generation returned no result")

        data["scripts"] = scripts

        save_state(3, data)

        log_event(f"Generated {len(scripts)} scripts")

    # STEP 4: MORNING REPORT
    if step < 4:

        report_path = write_morning_report(data["scripts"])

        log_event(f"Morning report saved: {report_path}")

        clear_state()

    log_event("Automation cycle completed")


# ==========================================
# SIX-HOUR NIGHT SHIFT
# ==========================================

def main():

    log_event("NIGHT SHIFT REEL CREW STARTED")

    for cycle in range(1, TOTAL_HOURS + 1):

        try:
            log_event(
                f"Starting shift hour {cycle}/{TOTAL_HOURS}"
            )

            run_cycle()

        except Exception as exc:

            log_event(f"Automation stopped due to error: {exc}")

            return

        if cycle < TOTAL_HOURS:

            log_event("Waiting one hour for next cycle")

            time.sleep(INTERVAL_SECONDS)

    log_event("NIGHT SHIFT REEL CREW FINISHED")


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()

