import act1 as g

hp = 5
coins = 0
torch_lit = False
fen_quest = False
map_a = False
map_b = False
has_lantern = False
fishing_line = False
rusty_key = False
has_salve = False
has_axe = False
knows_rot = False
read_page1 = False
village_rep = 0
chest_tries = 0


def die(message, again):
    global hp
    print()
    print(message)
    g.aura = g.aura - 500
    print("aura:", g.aura)
    print("(1) retry")
    print("(2) quit")
    if g.ask(2) == 1:
        hp = 5
        again()
    else:
        print("ok bye noob")


def hurt(amount, message, again):
    global hp
    hp = hp - amount
    print("-" + str(amount) + " hearts (hearts left: " + str(hp) + ")")
    if hp <= 0:
        die(message, again)
        return True
    return False


def forest():
    print()
    if g.bear_trapped:
        print("you step into a forest..")
    elif g.bear_angry:
        print("you step into a forest. something big is coming through the trees behind you.")
    elif g.bear_ally:
        print("you step into a forest. burr is next to you..")
    g.pause()
    if g.bear_angry:
        burr_night()
    else:
        clearing()


def burr_night():
    print()
    print("night falls. burr found you and hes still mad about the legs thing. he stomps away.")
    print("(1) say sorry")
    print("(2) climb a tree and wait it out")
    print("(3) run")
    choice = g.ask(3)
    if choice == 1:
        g.bear_angry = False
        if g.has_moss:
            g.has_moss = False
            g.bear_bond = g.bear_bond + 1
            print("you offer him the moss and say sorry. he sniffs it, grumbles, and eats it.")
        else:
            print("you say sorry with nothing to offer. burr swats you anyway, then feels bad and leaves.")
            if hurt(2, "ha ha get rekt (u apologized to a bear and it swatted u to death ahahaha)", burr_night):
                return
        g.pause()
        clearing()
    elif choice == 2:
        print("you climb a tree. burr sits under it all night like a security guard. by morning he gives up and leaves, still mad.")
        g.pause()
        clearing()
    else:
        die("ha ha get rekt (u tried to outrun a bear in the dark ahahaha)", burr_night)


def clearing():
    print()
    print("a clearing with three ways. a river to the west, an old road to the north, and darker woods to the east.")
    print("(1) west to the river")
    print("(2) north up the old road")
    print("(3) east into the darker woods")
    if g.has_torch and torch_lit == False:
        print("(4) light your torch with the flint")
        choice = g.ask(4)
    else:
        choice = g.ask(3)
    if choice == 1:
        river_bank()
    elif choice == 2:
        old_road()
    elif choice == 3:
        dark_pines()
    else:
        light_torch()


def light_torch():
    global torch_lit
    torch_lit = True
    g.aura = g.aura + 50
    print()
    print("you smack the flint and the oily cloth catches fire.torch lit. nice.")
    g.pause()
    clearing()


def river_bank():
    print()
    print("you get to the riverbank. an old fisherman named fen is fixing a net and doesnt look up.")
    print("(1) talk to fen")
    print("(2) try the ford")
    print("(3) take his boat")
    choice = g.ask(3)
    if choice == 1:
        fen_talk()
    elif choice == 2:
        ford()
    else:
        steal_boat()


def fen_talk():
    global fen_quest
    print()
    if fen_quest == False:
        print("\"ferry... three glow mushrooms,\"reeds. bring three. safe ones.\" he looks at you. \"mayor aldous been buying lanterns. a lot. weird.\"")
        print("(1) agree")
        print("(2) refuse")
        if g.ask(2) == 1:
            fen_quest = True
            reeds()
        else:
            river_bank()
    else:
        print("\"three mushrooms. reeds. go,\" fen says.")
        g.pause()
        reeds()


def reeds():
    picked = ""
    safe = 0
    print()
    print("a reed patch with five glowing mushrooms, 1 to 5. fen needs three safe ones. two are poison.")
    if g.has_moss:
        print("your moss glows bright near mushrooms 1, 3 and 5 and goes dull near 2 and 4. ok maybe the stinky moss were worth keeping")
    else:
        print("no clue which ones are safe. they all look wierd.")
    while safe < 3:
        print("pick a mushroom, 1 to 5")
        choice = g.ask(5)
        if str(choice) in picked:
            print("u already took that one.")
        else:
            picked = picked + str(choice)
            if choice == 2 or choice == 4:
                print("you got poisoned hahahahahaha.")
                if hurt(2, "ha ha get rekt (u ate a poison mushroom ahahaha)", reeds):
                    return
            else:
                safe = safe + 1
                print("safe mushroom. (" + str(safe) + " of 3)")
    fen_boat()


def fen_boat():
    global fishing_line
    fishing_line = True
    g.aura = g.aura + 50
    print()
    print("fen takes the mushrooms, nods once, and gives you some string. then he rows you across without saying a word.")
    g.pause()
    gate()


def ford():
    print()
    print("the ford is loud and fast. you can swim it or walk across a fallen log.")
    print("(1) swim for it")
    print("(2) walk the log")
    if g.ask(2) == 1:
        print("you swim. the current throws you around like a sock in a washing machine.")
        if hurt(2, "ha ha get rekt (u got swept away by a river hahahaha)", river_bank):
            return
        print("you crawl out on the other side soaking wet.")
    else:
        print("you balance across the log. dry.")
    g.pause()
    gate()


def steal_boat():
    global village_rep
    village_rep = village_rep - 1
    print()
    print("you take fens boat and row away. he yells at you from the bank in like three languages.")
    g.pause()
    gate()


def old_road():
    print()
    print("you walk up the old road. theres a burned cart in the middle of it, still smoking a little.")
    cart()


def cart():
    global map_a, coins, has_lantern
    while True:
        print()
        print("what do you do at the cart?")
        print("(1) take the torn map piece under it")
        print("(2) search the cart")
        print("(3) keep walking")
        choice = g.ask(3)
        if choice == 1:
            if map_a:
                print("u already took the map.")
            else:
                map_a = True
                print("map piece a. it shows a mountain with a flooded temple.")
        elif choice == 2:
            if has_lantern:
                print("you already searched it. nothing left but ash.")
            else:
                has_lantern = True
                coins = coins + 3
                print("you find 3 coins and a bent lantern.")
        else:
            bandit()
            return


def bandit():
    global rusty_key
    print()
    print("a bandit named rook steps out of the fog. \"hand it over,\" he says, fidgeting with a plastic knife like he practiced in a mirror.")
    print("(1) fight him")
    print("(2) bribe him")
    print("(3) sneak past")
    if g.bear_ally:
        print("(4) let burr growl")
        choice = g.ask(4)
    else:
        choice = g.ask(3)
    if choice == 1:
        if g.has_knife:
            print("you pull out the rusty knife. its not a good knife but its a knife. rook backs off after a messy fight and drops a rusty key as he runs.")
            if hurt(2, "ha ha get rekt (u got robbed by a bandit ahahaha)", bandit):
                return
            rusty_key = True
            road_end()
        else:
            die("ha ha get rekt (u tried to fistfight a bandit with a dagger ahahaha)", bandit)
    elif choice == 2:
        bribe()
    elif choice == 3:
        sneak()
    else:
        print("burr stomps out of the trees and growls. rook drops his dagger, screams, and runs. he leaves a rusty key behind.")
        rusty_key = True
        g.pause()
        road_end()


def bribe():
    global coins
    if coins >= 3:
        coins = coins - 3
        print("you hand over 3 coins. rook counts them twice and smiles.")
        g.pause()
        rook_camp()
    elif g.has_knife:
        g.has_knife = False
        print("you have no coins so you hand over the rusty knife. rook looks insulted and takes it anyway.")
        g.pause()
        rook_camp()
    else:
        print("you have nothing to bribe him with. rook looks offended.")
        g.pause()
        bandit()


def sneak():
    print()
    if torch_lit:
        print("you try to sneak with a lit torch (obviously a genius idea). rook sees you from a mile away and cuts you before you get past.")
        if hurt(2, "ha ha get rekt (u snuck up on a bandit with a torch ahahaha)", bandit):
            return
    else:
        print("you sneak past in the fog. rook never notices. nice.")
        g.aura = g.aura + 100
    g.pause()
    road_end()


def rook_camp():
    global map_b, village_rep
    print()
    print("rook takes you to his camp. over the fire he admits aldous pays him to find people sleeping in the hills.")
    print("(1) believe him")
    print("(2) doubt him")
    if g.ask(2) == 1:
        g.py_trust = g.py_trust + 1
        village_rep = village_rep - 1
        map_b = True
        print("rook hands you map piece b like he was waiting to give it to someone.")
    else:
        print("rook shrugs and points you down the road.")
    g.pause()
    road_end()


def road_end():
    print()
    print("the road bends and you can see the chimneys of thistledown through the trees.")
    g.pause()
    gate()


def dark_pines():
    print()
    print("the pines block out the sun. yellow eyes blink in the dark. wolves are circling you.")
    print("(1) hold up the torch")
    print("(2) climb a tree")
    print("(3) run")
    choice = g.ask(3)
    if choice == 1:
        if torch_lit:
            print("the wolves see the fire and back off whining.")
            g.pause()
            cabin()
        else:
            print("your torch isnt lit bro. the wolves are not scared of a stick.")
            if hurt(2, "ha ha get rekt (u waved a stick at wolves ahahaha)", dark_pines):
                return
            g.pause()
            cabin()
    elif choice == 2:
        print("you climb a tree and wait until the wolves leave. coming down you slip.")
        if hurt(1, "ha ha get rekt (u fell out of a tree ahahaha)", dark_pines):
            return
        g.pause()
        cabin()
    else:
        die("ha ha get rekt (u ran from wolves and got swallowed in one big gulp ahahaha)", dark_pines)


def cabin():
    global read_page1, knows_rot, has_salve, has_axe, chest_tries
    while True:
        print()
        print("a hunters cabin with three journal pages on the table and a locked chest in the corner.")
        print("(1) read page 1")
        print("(2) read page 2")
        print("(3) read page 3")
        print("(4) open the chest")
        print("(5) leave")
        choice = g.ask(5)
        if choice == 1:
            if read_page1 == False:
                read_page1 = True
                g.py_trust = g.py_trust + 1
            print("page 1: the py, a gauntlet that guards the valley, has been passed down for a thousand years.")
        elif choice == 2:
            knows_rot = True
            print("page 2: after the earthquake the hunter found animals sick with a black blob.")
        elif choice == 3:
            print("page 3:the chest code is the three numbers carved on antlers. 7, 2, 9.")
        elif choice == 4:
            if has_axe:
                print("the chest is empty now.")
            else:
                code = input("type the 3 digit code: ")
                if code == "729":
                    has_salve = True
                    has_axe = True
                    g.aura = g.aura + 100
                    print("click. inside is a bandage and a hunting axe. you take both.")
                else:
                    chest_tries = chest_tries + 1
                    print("wrong code. the lock zaps you.")
                    if chest_tries == 3:
                        chest_tries = 0
                        if hurt(1, "ha ha get rekt (u got zapped to death by a chest ahahaha)", cabin):
                            return
        else:
            print("the cabin door opens onto the village road.")
            g.pause()
            gate()
            return


def gate():
    global coins
    print()
    print("the gate of thistledown. a guard named brann is blocking the way. \"answer my riddle or no entry,\" he says. \"what has hands but cannot clap?\"")
    print("(1) answer the riddle")
    print("(2) pay 3 coins")
    print("(3) show him your glowing mark")
    if g.bear_ally:
        print("(4) let burr stand there")
        choice = g.ask(4)
    else:
        choice = g.ask(3)
    if choice == 1:
        answer = input("your answer: ").lower()
        if "clock" in answer:
            print("brann blinks. \"huh. thats right.\"")
            g.aura = g.aura + 100
            arrive()
        else:
            print("get rekt noob u got the riddle wrong ahahaha")
            gate()
    elif choice == 2:
        if coins >= 3:
            coins = coins - 3
            print("brann pockets the coins. \"riddles are overrated anyway.\"")
            arrive()
        else:
            print("you have no coins. brann looks offended.")
            gate()
    elif choice == 3:
        print("your mark glows. brann is stunned and steps aside.")
        arrive()
    else:
        print("burr just stands there and looks at brann. brann decides riddles are optional today.")
        arrive()


def arrive():
    print()
    print("you walk through the gate. thistledown is small and cozy and every window has the mayors banner in it. people stare at the mark on your arm. act 3 is still loading.")
    print()
    print("THE END")
    print("final aura:", g.aura)

