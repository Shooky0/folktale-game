import inputimeout
import readchar


print("---FOLKTALE GAME---")
def game_start():
    print ("You are in a small, dark room filled with tools and laptops. \nAfter 4 years of continuous dedication, you have finally built a time machine. \nYou have two options: to time travel to test, or to destroy it as it may harm humanity.")
    choicing = True
    while choicing:
            choice = input("What do you do?(Time travel or Destroy): ").strip().lower()
            if choice == "time travel":
                time_travel()
                choicing = False
            if choice == "destroy":
                destroy()
                choicing = False
            else:
                print("You didnt input a valid choice! trying again...")

def time_travel():
     print("You have decided to time travel.")
     print("Your machine supports going to the future or the past.")
     print("You can only travel to 2112 CE or 1950 CE.")
     
     choicing = True
     while choicing:
             choice= input("Where do you want to go?(Future or Past): ").strip().lower()
             if choice == "future":
                 future()
                 choicing = False
             if choice == "past":
                 past()
                 choicing = False
             else:
                 print("You didnt input a valid choice! trying again...")

def destroy():
     print("You are about to destroy it. You just picked the hammer.")
     print("Suddenly, a person teleports to your room and says he is from the future. He says that you must not destroy it.")
     print("You continued to break it. but suddenly he starts fighting with you.")
     print("You now have to fight with them. Are you ready?(type y to continue):")   
     while True:
        choice = readchar.readkey().lower()
        if choice == "y":
            fight()
            break 
        else:
            print("You didnt input a valid choice! trying again...")

def future():
     print("YEAR 2112 CE") 
     print("You see almost everyone is a robot, so you're the odd one out.")
     print("One robot sees you and immediately flags you as an intruder.")
     print("You now have to fight with it. Are you ready?(type y to continue):")
     while True:
          choice = readchar.readkey().lower()
          if choice == "y":
               fight()
               break
          else:
               print("You didnt input a valid choice! trying again...")
def past():
     print("YEAR 1950 CE")
     print("Everybody is wearing very basic clothes and because you came from the 'future', you were wearing things that defenitely made you odd one out.")   
     print("One person sees you and immediately wants to throw fists at you.")
     print("You now have to fight with them. Are you ready?(type y to continue):")   
     while True:
         choice = readchar.readkey().lower()
         if choice == "y":
              fight()
              break 
         else:
              print("You didnt input a valid choice! trying again...")
game_start()