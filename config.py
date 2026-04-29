import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_FILE = os.path.join(BASE_DIR, "data", "data.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
LOG_DIR = os.path.join(BASE_DIR, "logs")

REPORT_FILE = os.path.join(OUTPUT_DIR, "report.txt")
LOG_FILE = os.path.join(LOG_DIR, "analytics.log")

NUM_OF_STEPS = 3

REPORT_TEMPLATE = (
    "Report:\n\n"
    "We made {num_of_obs} observations by tossing a coin: "
    "{num_of_tails} were tails and {num_of_heads} were heads. "
    "The probabilities are {tails_pct}% and {heads_pct}%, respectively. "
    "Our forecast is that the next {steps} observations will be: "
    "{pred_tails} tail(s) and {pred_heads} head(s)."
)
