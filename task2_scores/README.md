# Task 2: Student Scores Analysis

This script fetches student scores, works out the class average, and draws
a bar chart with the average marked on it.

## How it works
It requests JSON from `API_URL`, calculates the average, and prints each
student's score along with whether they're above or below it. Then it draws
a bar chart with a dashed red line at the average and saves it as
`scores_chart.png`.

## Running it
```
pip install -r requirements.txt
python main.py
```

## Assumptions I made
- The API returns JSON like this:
  `[{"name": "Asha", "score": 82}, {"name": "Ravi", "score": 74}]`
- The task didn't give a real scores API, so `API_URL` is a placeholder.
  When the request fails, the script prints the reason and switches to
  built-in sample data so the rest still runs. To use real data, replace
  the URL with any endpoint that returns the format above.
- An empty list of students won't crash it. It just says there's no data.

## Files
- `main.py`: the script
- `scores_chart.png`: the chart, regenerated every run
- `requirements.txt`: `requests` and `matplotlib`

## Output
Average score: 80.00