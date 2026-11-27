score = 0

def add_driver(drivers, points, races):
    score = 0
    name = input("What is the name of the driver you want to add? ")
    drivers.append(name)
    for i in range(races):
        position = input(f"Where did {name} place in race {i+1}: ")
        while not position.isdigit():
            print("Valid placements only please")
            position = input(f"Where did {name} place in race {i+1}: ")
        place = int(position)   
        if place == 1:
            score+=25
        elif place == 2:
            score+=18
        elif place == 3:
            score+=15
        elif place == 4:
            score+=12
        elif place == 5:
            score+=10
        elif place == 6:
            score+=8
        elif place == 7:
            score+=6
        elif place == 8:
            score+=4
        elif place == 9:
            score+=2
        elif place == 10:
            score+=1
        else:
            score+=0
    points.append(score)
    

def show_championship(drivers, points):
    sorted_drivers = drivers.copy()
    sorted_points = points.copy()
    if len(sorted_drivers) > 0:
        for i in range(len(sorted_points)):
            for e in range(i+1, len(sorted_points)):
                if sorted_points[e] > sorted_points[i]:
                    sorted_points[i], sorted_points[e] = sorted_points[e], sorted_points[i]
                    sorted_drivers[i], sorted_drivers[e] = sorted_drivers[e], sorted_drivers[i]
                
        print("------DRIVERS CHAMPIONSHIP TABLE------")
        print("(P) (DRIVER - POINTS)")
    else:
        print("You need to add more drivers to have a table.")
    
    for i in range(len(sorted_drivers)):
        print(f"({i+1})  {sorted_drivers[i]} - {sorted_points[i]}")
    
    if len(sorted_drivers) >= 3:
        podium = sorted_drivers[:3]
        print(f"THE TOP 3 DRIVERS THIS SEASON WAS {", ".join(podium)}")
    else:
        print("There were not enough drivers for a podium.")
        
    if len(sorted_drivers) > 0:
        print(f"\nYOUR WORLD CHAMPION IS...\n{sorted_drivers[0].upper()}")
    else:
        print("You need to add more drivers to have a champion.")