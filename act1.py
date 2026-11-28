import time

aura = 0
wrong = 0
found_67 = False

searched_floor = False
has_torch = False
has_knife = False
has_moss = False
passage_collapsed = False
talked = False
saw_mural = False
asked_py = False
py_trust = 0
bear_bond = 0
bear_ally = False
bear_trapped = False
bear_angry = False


def ask(count):
    global aura, wrong, found_67, py_trust
    while True:
        answer = input("> ")
        if answer.isdigit() and 1 <= int(answer) <= count:
            return int(answer)
        if answer == "67":
            if found_67 == False:
                found_67 = True
                aura = aura + 67
                print("67!!! +67 aura")
            else:
                print("67. we already did this one.")
        else:
            wrong = wrong + 1
            print("bro pick one of the numbers. a snake ate you temporarily.")
            if wrong == 3:
                print("the snake spits you out and whispers: just type the numberrrrr.")
            if wrong == 6:
                py_trust = py_trust + 1
                print("something is laughing at you.")


def pause():
    input("(press enter)")


def death(message):
    global aura
    print()
    print(message)
    aura = aura - 500
    print("aura:", aura)
    print("(1) Retry")
    print("(2) Quit")
    if ask(2) == 1:
        wake_up()
    else:
        print("bye")


def wake_up():
    print()
    print("You wake up in a dark cave with zero memory, and a weird glowing mark on your arm. There are two narrow tunnels from here.")
    print("(1) Left")
    print("(2) Right")
    if searched_floor == False:
        print("(3) Feel around the floor")
        choice = ask(3)
    else:
        choice = ask(2)
    if choice == 1:
        left_room()
    elif choice == 2:
        bear_tunnel()
    else:
        search_floor()


def search_floor():
    global searched_floor, has_torch, aura
    searched_floor = True
    has_torch = True
    aura = aura + 50
    print()
    print("Your hand find a stick that smells like oil, with two rocks next to it.The wall says: DONT LET ANYONE WEAR THE PY.")
    pause()
    wake_up()


def left_room():
    print()
    if passage_collapsed:
        print("You're back at the small room again. The narrow passage is totally collapsed now, so that is a no.")
        print("(1) Stay out")
        ask(1)
        moss_room()
    else:
        print("You walk down the left tunnel and hope to find a way out. Soon you reach a small room with a narrow passage.")
        print("(1) Go inside the passage")
        print("(2) Stay out")
        if ask(2) == 1:
            spider()
        else:
            moss_room()


def moss_room():
    global has_moss
    print()
    print("A dead end. The walls are covered in moss.")
    if has_moss == False:
        print("(1) Take the moss")
        print("(2) Leave it")
        if ask(2) == 1:
            has_moss = True
            print("You peel off a handful of moss. It smells terrible, but it probably heals stuff.")
            pause()
    else:
        print("(1) Leave")
        ask(1)
    wake_up()


def spider():
    print()
    print("You squeeze into the narrow passage and find a giant spider. It looks hungry. Like,really hungry.")
    print("(1) Fight it")
    print("(2) Run")
    if has_torch:
        print("(3) Light the torch and throw the torch")
        choice = ask(3)
    else:
        choice = ask(2)
    if choice == 1:
        death("you tried to fight a spider. it swallowed you in one big gulp. u got clocked. cya")
    elif choice == 2:
        bear_blocking()
    else:
        spider_flees()


def spider_flees():
    global aura
    aura = aura + 100
    print()
    print("You smack the flint, the oily cloth catches fire, and you yeet the torch at the spider. It screams and runs.")
    print("(1) Take the knife")
    print("(2) Study the mural")
    if ask(2) == 1:
        take_knife()
    else:
        mural()


def mural():
    global saw_mural, py_trust
    if saw_mural == False:
        saw_mural = True
        py_trust = py_trust + 1
    print()
    print("Something in the mural has your face. The glove on its arm glows the same color as the mark on yours. Whatever the Py is, it was a big deal.")
    pause()
    take_knife()


def take_knife():
    global has_knife, passage_collapsed
    has_knife = True
    passage_collapsed = True
    print()
    print("You grab the rusty knife. The passage collapses behind you, which is not ideal. Another tunnel spits you back out at the start.")
    pause()
    wake_up()


def bear_blocking():
    print()
    print("You run back to the start, but now a giant bear is blocking the right tunnel. There is no other way out. Where do you hit it, or do you try talking?")
    print("(1) Hit its head")
    print("(2) Hit its legs")
    print("(3) Talk to it")
    choice = ask(3)
    if choice == 1:
        death("you hit the bear in the head. it got mad and hit you back, harder. bro. skill issue.")
    elif choice == 2:
        chase()
    else:
        bear_talk()


def bear_tunnel():
    print()
    print("You walk down the right tunnel in the cold and spot a glimmer of light. You run toward it, but a huge bear blocks your path. Fight it, run, or try talking?")
    print("(1) Fight")
    print("(2) Run")
    print("(3) Talk to it")
    choice = ask(3)
    if choice == 1:
        death("you tried to fight a bear. it swallowed you in one big gulp. again. wow.")
    elif choice == 2:
        exit_trapped()
    else:
        bear_talk()


def bear_talk():
    global talked, bear_bond, aura, asked_py, py_trust, bear_ally
    print()
    if talked == False:
        talked = True
        bear_bond = bear_bond + 2
        aura = aura + 100
        print("The bear stops, sniffs you, and sits back on his haunches.")
        print("\"bro u finally woke up,\" he says. \"you been out a hundred years, Warden. that's crazy. name's Burr. ask me anything :D.\"")
    while True:
        print()
        print("(1) Who am I?")
        print("(2) What is the Py?")
        print("(3) How do I get out of here?")
        choice = ask(3)
        if choice == 1:
            print("\"You're the Warden,\" Burr says. \"You chose to sleep here and made me promise not to say why. I take promises seriously.\"")
        elif choice == 2:
            if asked_py == False:
                asked_py = True
                py_trust = py_trust + 1
            print("\"The Py is a gauntlet (DO NOT EVEN THINK ABOUT THE INFINITY GAUNTLET >:()), \" Burr says. \"Everybody in the village got that twisted. And you made yourself forget the rest. no cap.\"")
        else:
            bear_ally = True
            print("\"Follow me,\" Burr says. \"This way. fewer rocks.\"")
            pause()
            exit_with_bear()
            return


def chase():
    print()
    print("You smash the bear in the legs and it falls. You run for the light, and the bear is already back up and chasing you.")
    time.sleep(1)
    print("run")
    time.sleep(1)
    print("run.")
    time.sleep(1)
    print("runn.....")
    time.sleep(1)
    print("DIVE")
    time.sleep(1)
    exit_angry()


def exit_trapped():
    global bear_trapped
    bear_trapped = True
    print()
    print("You sprint past the bear with it right behind you, find the light, and dive out. The cave's rocks fall behind you and Burr is sealed inside. You feel kind of bad about that.")
    pause()
    forest()


def exit_angry():
    global bear_angry
    bear_angry = True
    print()
    print("You dive out of the cave and see the glorious outside. The bear runs out after you, and he is not happy. Not great.")
    pause()
    forest()


def exit_with_bear():
    global aura
    aura = aura + 200
    print()
    print("You walk out into the sunlight with Burr right beside you. it's nice an peaceful. WWWW.")
    pause()
    forest()


def forest():
    print()
    if bear_trapped:
        print("You step into a forest. You're done with Act 1.")
    elif bear_angry:
        print("You step into a forest. You're done with Act 1..")
    elif bear_ally:
        print("You step into a forest You're done with Act 1..")
    print()
    print("THE END")
    print("final aura:", aura)


print("ADVENTURE OF THE PY")
print("(1) Start")
print("(2) Quit")
if ask(2) == 1:
    wake_up()
else:
    print("then wyd u open ts? bye ig")
