
import random
from collections import Counter

tokens = ["failed", "timed", "been", "closed"]
probabilities = [0.45, 0.30, 0.15, 0.10]


def predict_next_token(temperature=1.0):
    weights = [
        p ** (1 / temperature)
        for p in probabilities
    ]

    return random.choices(
        tokens,
        weights=weights,
        k=1
    )[0]


for temperature in [0.1, 0.5, 1.0, 2.0]:
    results = Counter(
        predict_next_token(temperature)
        for _ in range(1000)
    )

    print(f"\nTemperature: {temperature}")

    for token, count in results.most_common():
        print(f"{token}: {count / 10:.1f}%")

