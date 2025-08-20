# raw_data.py
# Creates a deterministic, realistic portfolio CSV for RAWGraphs Circle Packing
# Based on the SHA-256 hash of your email: 23f2004491@ds.study.iitm.ac.in

import hashlib
import random
import csv
from collections import defaultdict

EMAIL = "23f2004491@ds.study.iitm.ac.in"
OUT_CSV = "portfolio.csv"
N_ROWS = 18  # 15–20 rows

# Sectors and candidate assets (diversified & realistic)
SECTORS = {
    "Technology": [
        "Apple", "Microsoft", "NVIDIA", "Alphabet", "Amazon",
        "Adobe", "Salesforce", "Oracle"
    ],
    "Finance": [
        "JPMorgan", "Goldman Sachs", "Visa", "Mastercard",
        "Morgan Stanley", "Bank of America"
    ],
    "Healthcare": [
        "UnitedHealth", "Johnson & Johnson", "Pfizer",
        "Eli Lilly", "Merck", "AbbVie"
    ],
    "Energy": [
        "ExxonMobil", "Chevron", "ConocoPhillips", "BP", "Shell"
    ],
    "Consumer": [
        "Procter & Gamble", "Coca-Cola", "PepsiCo", "Nike", "Walmart"
    ],
}

def seed_from_email(email: str) -> int:
    digest = hashlib.sha256(email.encode("utf-8")).hexdigest()
    # Use first 16 hex chars for a stable 64-bit seed
    return int(digest[:16], 16)

def generate_rows(email: str, n_rows: int):
    seed = seed_from_email(email)
    rng = random.Random(seed)

    # Choose sectors proportionally (tech/finance often heavier)
    sector_weights = {
        "Technology": 0.28,
        "Finance": 0.22,
        "Healthcare": 0.18,
        "Consumer": 0.17,
        "Energy": 0.15,
    }

    sectors = list(sector_weights.keys())
    weights = [sector_weights[s] for s in sectors]

    rows = []
    chosen_pairs = set()

    def pick_unique_pair():
        # Ensure (sector, asset) uniqueness
        for _ in range(1000):
            sector = rng.choices(sectors, weights=weights, k=1)[0]
            asset = rng.choice(SECTORS[sector])
            pair = (sector, asset)
            if pair not in chosen_pairs:
                chosen_pairs.add(pair)
                return pair
        # Fallback (shouldn't happen)
        return rng.choice(sectors), rng.choice(SECTORS[sector])

    # Set a total portfolio value and split it into n_rows realistic chunks
    total_value = rng.randint(2_500_000, 6_000_000)  # 2.5M–6M
    # Generate random positive parts summing to ~1.0
    raw_parts = [rng.random() ** 1.2 for _ in range(n_rows)]
    norm = sum(raw_parts)
    parts = [p / norm for p in raw_parts]

    for p in parts:
        sector, asset = pick_unique_pair()
        # Enforce minimum ticket sizes and realistic range
        amt = max(75_000, int(total_value * p))
        rows.append({
            "sector": sector,
            "asset": asset,
            "investment": amt
        })

    return rows

def write_csv(rows, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["sector", "asset", "investment"])
        w.writeheader()
        w.writerows(rows)

def summarize(rows):
    by_sector = defaultdict(int)
    for r in rows:
        by_sector[r["sector"]] += r["investment"]
    return dict(sorted(by_sector.items(), key=lambda x: -x[1]))

if __name__ == "__main__":
    rows = generate_rows(EMAIL, N_ROWS)
    write_csv(rows, OUT_CSV)

    # Console summary for your README if you want to copy it
    print(f"Generated {len(rows)} rows -> {OUT_CSV}")
    totals = summarize(rows)
    for s, v in totals.items():
        print(f"{s:<12}  {v:>12,}")
