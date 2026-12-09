import secrets
import string

def generate_password(length=15, use_special=False):
    characters = string.ascii_letters + string.digits
    if use_special:
        characters+=string.punctuation
    password = ''.join(secrets.choice(characters) for _ in range(length))
    return password
while True:
    while True:
        raw_input=input("enter 1-30 for password length, enter for base length (15): ")
        if raw_input=="":
            user_length=15
            break
        try:
            user_length=int(raw_input)
            if 1 <= user_length <= 30:
                break
            else:
                print("hmmm very illiterate fat boy choose 1 to 30")
        except ValueError:
            print("type in valid number or youre getting nuked")

    while True:
        special_choice = input("do you want special characters (y/n): ").strip().lower()
        if special_choice in ("y", "yes"):
            include_special=True
            break  
        elif special_choice in ("n", "no"):
            include_special=False
            break
        else:
            print("you very bad failure kim jong un coming to eat you")


    print("heres your password you lazy ass remember to save it:", generate_password(user_length, include_special))
    while True:
        again=input("do you want another password couch potato").strip().lower()
        if again in ("y","yes","n","no"):
            break
        else:
            print("im going to summon sheisty shay, the big h and eo cheese if you don't enter a valid answer")
    if again in ("n","no"):
        print("smart decision, create your own passwords next time little timmy")
        break
