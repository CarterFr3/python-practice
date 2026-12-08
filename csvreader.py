import csv

from pathlib import Path

csv_path = Path(__file__).parent / "pythonTest - Sheet1.csv"
with open(csv_path, mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    

    
    for row in reader:
        name = row["channelUsername"]
        likes = row["likes"]
        if int(row["likes"]) > 200:
            print(f"Creator Name: {name} | Likes: {likes}")
            