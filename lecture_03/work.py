from pathlib import Path
import csv

def merge_scores(folder):                     # step 5
    passed = 0
    for path in Path(folder).glob("*.csv"):   # step 1
        with open(path) as f:                 # step 2
            for row in csv.DictReader(f):     # step 3
                if int(row["score"]) >= 60:   # step 4
                    passed = passed + 1
    return passed

print(merge_scores("data"), "passed")