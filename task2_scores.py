"""Task 2: fetch student scores, compute the average, draw a bar chart.

Assumption: there is no standard public "student scores" API, so SCORES_URL
should point to a JSON list like [{"name": "Asha", "score": 78}, ...]
. If the call fails, the script falls
back to SAMPLE_DATA so it still runs offline.
"""
import requests
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # no display needed, just save the image
import matplotlib.pyplot as plt

SCORES_URL = "http://127.0.0.1:5000/students"  # replace with your own
SAMPLE_DATA = [
    {"name": "Asha", "score": 78}, {"name": "Ravi", "score": 91},
    {"name": "Meena", "score": 65}, {"name": "Karthik", "score": 84},
    {"name": "Sneha", "score": 72}, {"name": "Imran", "score": 55},
]


def get_scores():
    try:
        resp = requests.get(SCORES_URL, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        if not data:
            raise ValueError("empty response")
        return data
    except (requests.RequestException, ValueError) as e:
        print(f"Using sample data ({e})")
        return SAMPLE_DATA


def main():
    df = pd.DataFrame(get_scores())
    df["score"] = pd.to_numeric(df["score"], errors="coerce")
    df = df.dropna(subset=["score"])

    avg = df["score"].mean()
    print(f"Average score: {avg:.2f} across {len(df)} students")

    plt.figure(figsize=(8, 5))
    plt.bar(df["name"], df["score"], color="steelblue")
    plt.axhline(avg, color="red", linestyle="--", label=f"Average {avg:.1f}")
    plt.xlabel("Student")
    plt.ylabel("Test score")
    plt.title("Student test scores")
    plt.legend()
    plt.tight_layout()
    plt.savefig("scores_chart.png", dpi=150)
    print("Chart saved to scores_chart.png")


if __name__ == "__main__":
    main()
