import json
import pandas as pd
def statistics_1(name):
    stats = "C:\\Users\\padma\\OneDrive\\Desktop\\Number_guessing\\Data\\stats.json"
    with open(stats, "r") as f:
        data = json.load(f)
    if data[name]["games_played"] != 0:
        data[name]["average attempts"] = data[name]["total attempt"] / data[name]["games_played"]
    else:
        data[name]["average attempts"] = 0
    with open(stats, "w") as f:
        json.dump(data, f, indent=4)
    df = pd.DataFrame(data)
    print(df)