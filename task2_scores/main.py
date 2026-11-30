import requests
import matplotlib.pyplot as plt

API_URL = "https://example.com/api/scores"

CHART_FILE = "scores_chart.png"

SAMPLE_DATA = [
    {"name": "Asha", "score": 82},
    {"name": "Ravi", "score": 74},
    {"name": "Meena", "score": 91},
    {"name": "John", "score": 65},
    {"name": "Sara", "score": 88},
]


def get_scores():
    """Fetch student scores from the API, or use sample data if that fails."""
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        print("Fetched scores from the API.")
        return response.json()
    except (requests.RequestException, ValueError) as err:
        print("API failed, using sample data instead. Reason:", err)
        return SAMPLE_DATA


def calculate_average(scores):
    if not scores:
        return 0
    return sum(scores) / len(scores)


def draw_chart(names, scores, average):
    plt.figure(figsize=(8, 5))
    plt.bar(names, scores, color="steelblue")
    plt.axhline(average, color="red", linestyle="--", label=f"Average ({average:.1f})")
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.title("Student Test Scores")
    plt.legend()
    plt.tight_layout()
    plt.savefig(CHART_FILE)  
    print(f"Chart saved as {CHART_FILE}")
    plt.show()


def main():
    students = get_scores()

    if not students:
        print("No student data to work with.")
        return

    names = [s["name"] for s in students]
    scores = [s["score"] for s in students]

    average = calculate_average(scores)
    print(f"Average score: {average:.2f}")

    for name, score in zip(names, scores):
        position = "above" if score >= average else "below"
        print(f"  {name}: {score} ({position} average)")

    draw_chart(names, scores, average)


if __name__ == "__main__":
    main()