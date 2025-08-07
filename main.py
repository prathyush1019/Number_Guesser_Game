import json
from game import game_start
from get_name import get_name
from statistics import statistics_1

def main():
    stats = "C:\\Users\\padma\\OneDrive\\Desktop\\Number_guessing\\Data\\stats.json"
    name = get_name()
    with open(stats, "r") as f:
        data = json.load(f)
    if name in data:   
        print("Welcome back",name)
    else:
        data[name] = {"games_played": 0, "wins": 0, "losses": 0, "total attempt": 0, "average attempts": 0}
        with open(stats, "w") as f:
            json.dump(data, f,indent=4)

    option = int(input("Select the numbers with respect to your choice\n1.Game\n2.Stats\n3.Exit\n"))
    
    if option == 3:
        exit()
    elif option == 2:
        statistics_1(name)

    elif option == 1:
        game_start(name)
    else:
        print("Invalid option")

if __name__ == '__main__':
    main()
