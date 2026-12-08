import csv

from pathlib import Path

csv_path = Path(__file__).parent / "pythonTest - Sheet1.csv"
with open(csv_path, mode="r", newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))
    

def popular_creators(rows, min_likes):
    result = []
    for row in rows:
        name = row["channelUsername"]
        likes = int(row["likes"])
        if likes > min_likes:
            result.append(name)
    return result
    
print(popular_creators(rows, 200))
assert popular_creators(rows, 200) == ["JatthewsVR", "lewyvr"]            