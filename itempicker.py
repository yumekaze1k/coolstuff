import random

def pick_random():
    options=[]

    while True:
        item=input("enter an item to add to the list (or type 'done' to finish): ")

        if item.lower() == "done":
            break
        options.append(item)

    if len(options) > 0:
        winner = random.choice(options)
        print(f"\nThe computer chose: {winner}")
        
    else:
        print("sonion what is there to choose from")


pick_random()
