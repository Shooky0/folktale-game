import random # for computer's choice
import time # to count how long you played
import readchar #to immediately get value without player entering


program_start_time = time.perf_counter()

print("---FOLKTALE GAME---")



def game_start():
    print(
        "You are in a small, dark room filled with tools and laptops.\n"
        "After 4 years of continuous dedication, you have finally built a time machine.\n"
        "You have two options: to time travel to test, or to destroy it as it may harm humanity.\n"
    )
    choicing = True
    while choicing:
        choice = input("What do you do?(Time travel or Destroy): ").strip().lower()
        if choice == "time travel":
            time_travel()
            choicing = False
        elif choice == "destroy":
            destroy()
            choicing = False
        else:
            print("You didn't input a valid choice! Trying again...")


def time_travel():
    print("You have decided to time travel.")
    print("Your machine supports going to the future or the past.")
    print("You can only travel to 2112 CE or 1950 CE.")

    choicing = True
    while choicing:
        choice = input("Where do you want to go?(Future or Past): ").strip().lower()
        if choice == "future":
            future()
            choicing = False
        elif choice == "past":
            past()
            choicing = False
        else:
            print("You didn't input a valid choice! Trying again...")


def destroy():
    print("You are about to destroy it. You just picked the hammer.")
    print(
        "Suddenly, a person teleports to your room and says he is from the future. "
        "He says that you must not destroy it."
    )
    print("You continued to break it. but suddenly he starts fighting with you.")
    print("You now have to fight with them. Are you ready?(type y to continue):")
    while True:
        choice = readchar.readkey().lower()
        if choice == "y":
            result = fight()
            if result == "won":
                print("You won!")
                key_find()
            else:
                game_end()
            break
        else:
            print("You didn't input a valid choice! Trying again...")


def future():
    print("YEAR 2112 CE")
    print("You see almost everyone is a robot, so you're the odd one out.")
    print("One robot sees you and immediately flags you as an intruder.")
    print("You now have to fight with it. Are you ready?(type y to continue):")
    while True:
        choice = readchar.readkey().lower()
        if choice == "y":
            result = fight()

            if result == "won":
                print("You won!")
                future_tt()
            else:
                game_end()
            break
        else:
            print("You didn't input a valid choice! Trying again...")


def future_tt():
    print(
        "Now you see another time machine in one of the only left human operated stores "
        "that is compatible with you.\nYou quickly hide from other robots and get inside the store."
    )
    print("Now you have two options, to go in the time machine back to present or dont.")
    choicing = True
    while choicing:
        choice = input("What is your choice?(enter or leave): ").strip().lower()
        if choice == "enter":
            print(
                "You get back to your present room. You live your normal life. "
                "You decide to not share any information about it."
            )
            print("But soon due to loneliness, you get sick and pass away")
            game_end()
            choicing = False
        elif choice == "leave":
            print(
                "You leave the store. Soon many robots get the news of an intruder, "
                "so they hold you hostage and soon they use you for their scientific research."
            )
            game_end()
            choicing = False
        else:
            print("You didn't input a valid choice! Trying again...")


def past():
    print("YEAR 1950 CE")
    print(
        "Everybody is wearing very basic clothes and because you came from the 'future', "
        "you were wearing things that definitely made you the odd one out."
    )
    print("One person sees you and immediately wants to throw fists at you.")
    print("You now have to fight with them. Are you ready?(type y to continue):")
    while True:
        choice = readchar.readkey().lower()
        if choice == "y":
            result = fight()
            if result == "won":
                print("You won!")
                teach_past_tt()
            else:
                game_end()
            break
        else:
            print("You didn't input a valid choice! Trying again...")


def teach_past_tt():
    print(
        "You see a student trying to create a concept of time travel, "
        "but his 1 year of work was completely wrong."
    )
    print("He sees you and immediately begs you to teach him. Do you?")
    choicing = True
    while choicing:
        choice = input("Will you teach him?(yes / no): ").strip().lower()
        if choice == "yes":
            past_tt_done()
            choicing = False
        elif choice == "no":
            print(
                "You go past him and live your life. "
                "but because of improper amenities, soon you get ill."
            )
            game_end()
            choicing = False
        else:
            print("You didn't input a valid choice! Trying again...")


def past_tt_done():
    print("After just 2 months, his time machine was complete.")
    print(
        "He now wants you to test it by going inside it. "
        "It might be your only chance to go back to present."
    )
    print(
        "But the machine is not completely correct, "
        "and has 50 percent chance to corrupt you into the time matrix."
    )
    choicing = True
    computer_choice = random.choice(["present", "matrix"])
    while choicing:
        choice = input("Will you go inside the time machine?(yes / no): ").strip().lower()
        if choice == "yes":
            if computer_choice == "present":
                print(
                    "You get back to your present room. You live your normal life. "
                    "You decide to not share any information about it."
                )
                print("But soon due to loneliness, you get sick and pass away")
                game_end()
            else:
                print(
                    "You were just about to be completely going to present "
                    "but because you had left one thing, the debug, "
                    "you were corrupted into the time matrix."
                )
                game_end()
            choicing = False
        elif choice == "no":
            print(
                "You go past him and live your life. "
                "but because of improper amenities, soon you get ill."
            )
            game_end()
            choicing = False
        else:
            print("You didn't input a valid choice! Trying again...")


def game_end():
    total_time = time.perf_counter() - program_start_time
    minutes, seconds = divmod(int(total_time), 60)
    print("\n--- GAME OVER ---")
    print(f"Total playtime: {minutes}m {seconds}s ({total_time:.2f} seconds)")
    replay = input("Do you want to play again?(yes/no):").strip().lower()
    if replay == "yes":
        game_start()
    elif replay =="no":
        pass
    else:
        print("Invalid input! Considering it as a no...")


def fight():
    print("You have to hit 'g' to a certain amount (between 5-10 times) to completely damage the opponent.")
    print("You have 3 tries to guess the amount")
    target_count = random.randint(5, 10)
    tries = 0
    while tries<3:
        dmg_value = str(input("Enter your-guess-amount of 'g's to damage: ")).strip().lower()
        if set(dmg_value) != {"g"}:
            print("Invalid attack! Only type the letter 'g'.")
            continue
        if len(dmg_value) == target_count:
            return "won"
        elif len(dmg_value) < target_count:
            print("Too less! The opponent blocked it.")
            tries+=1
        else:
            print("Too much! The opponent dodged it.")
            tries+=1
    if tries==3:
        return "lost"


def key_find():
    print("But the person was clever and quickly hid the key of lock into your keyboard.")
    print(
        "He says the key is between 'K' and 'T' of the alphabet "
        "('K' and 'T' are included). You have 5 tries."
    )
    key_place = random.choice(["k", "l", "m", "n", "o", "p", "q", "r", "s", "t"])
    tries = 0
    while tries < 5:
        print("Type your guess: ")
        choice = readchar.readkey().lower()
        if choice == key_place:
            print("You opened the lock!")
            while True:
                sureity = (
                    input("Are you sure you want to destroy the time machine?(yes / no): ")
                    .strip()
                    .lower()
                )
                if sureity == "yes":
                    print(
                        "The machine was destroyed. But dont think your years have been wasted. "
                        "You will be able to create a new one, faster, or can even apply it in other projects!"
                    )
                    print(
                        "Moral of this game: Even though something you built was destroyed, "
                        "your knowledge can never be."
                    )
                    game_end()
                    return
                elif sureity == "no":
                    print("Then that means you would like to time travel.")
                    time_travel()
                    return
                else:
                    print("You didn't input a valid choice! Trying again...")
        else:
            tries += 1
            print(f"Wrong! {5 - tries} tries left.")

    print(f"\nOut of tries! The key was '{key_place.upper()}'. You couldn't destroy the machine.")
    game_end()



game_start()