import time

print("ADVENTURE OF THE PY")
start = input("Would you like to start? Yes, or No?")

def exitcave():
    print("You dive out of the cave and see the glorious outside. The cave's rocks fall behind you and the bear is now trapped. But it's not over. You're now stuck in a forest and must find a way out of here.")

def startgame():
    print("You wake up and find yourself in a dark cave. There are two narrow tunnels from here. Which one do you choose? (1) Left or (2) Right? ")
    tunnelchoice = input("> ")
    if tunnelchoice == "1":
        print(" ")
        print("You walk down the left and hope to find a way out. Soon enough, you reach a small room with a narrow passage. Do you go inside? (1) Yes or (2) No? ")
        print(" ")
        input("> ")
        if input("> ") == "1":
            spider()
    if tunnelchoice == "2":
        print(" ")
        print(f"You walk down the right in the cold cave and look to see a glimmer of light. You run towards the light but as you get closer, you see a large bear blocking your path. Do you fight the bear or run away? (1) Fight or (2) Run? ")
        input("> ")
        if input("> ") == "1":
            print("You try to fight the bear but it swallows you in one big gulp. Bye. you're dead. Cya. You can get out now.")
        if input("> ") == "2":
            print("You run away and it chases you. Soon, you find light! Your run towards it and dive out.")
            exitcave()
    else:
        print(" ")
        print("Choose a valid option. A snake eats you temporaily for now.")
        startgame()

if start == "Yes":
    startgame()
if start == "No":
    print("uh ok guess not bruv 😭✌️")


def spider():
    print(" ")
    print("You enter the narrow passage and find a giant spider! It looks hungry. Do you fight it or run away? (1) Fight or (2) Run? ")
    print(" ")
    input("> ")
    if input("> ") == "1":
        print("You try to fight it but it swallows you in one big gulp. Bye. you're dead. Cya. You can get out now.")
    if input("> ") == "2":
        print("You're back to the start, but now there's a giant bear blocking your path. You have no other choice but to fight it. Where do you want to hit it? (1) Head or (2) Legs? ")
        print(" ")
        input("> ")
        if input("> ") == "1":
            print("You hit the bear in the head and it gets angry, attacks you, and you die. Cya. You can get out now. Game over.")

        if input("> ") == "2":
            print("You hit the bear in the legs and it falls down. You run away and look to the right. You see light! The exit! The bear is still chasing you so you run and run")
            time.sleep(2)
            print("run")
            time.sleep(2)
            print("run.")
            time.sleep(2)
            print("runn.....")
            time.sleep(1)
            print("DIVE")
            exitcave()


