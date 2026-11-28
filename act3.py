import random
import act1 as g
import act2 as a

have_key = False
bog_done = False
safe_path = random.randint(1, 3)
wren_wrong = 0
paid_directions = False
aldous_suspects = False
aldous_spared = False
aldous_follows = False
saw_temple_mural = False
panels = ""
asked_py = False


def choose(keys, texts):
    n = 0
    while n < len(texts):
        print("(" + str(n + 1) + ") " + texts[n])
        n = n + 1
    return keys[g.ask(len(texts)) - 1]


def arrive():
    global aldous_suspects
    print()
    print("a guy in a very shiny mayor hat strolls up to you. everyone else in town is staring at the mark on your arm.")
    print("\"hey boy, im the mayor. muahhahahaa. uh yea so like uh you're a guardian? what do you do again?\"")
    keys = ["truth", "lie", "mark", "punch"]
    texts = ["tell the truth (\"i guard the py\")", "lie (\"i guard sheep\")", "show him the glowing mark", "punch the mayor"]
    if g.bear_ally:
        keys.append("burr")
        texts.append("let burr growl")
    choice = choose(keys, texts)
    if choice == "truth":
        aldous_suspects = True
        a.village_rep = a.village_rep + 1
        print("you tell him the truth. aldous smiles way too wide. \"oh nice. a guardian. how... convenient.\"")
    elif choice == "lie":
        print("sheep guardian. he squints at you for like ten seconds and then buys it. for now.")
    elif choice == "mark":
        aldous_suspects = True
        g.aura = g.aura + 50
        print("the whole crowd gasps. some guy drops his bread. aldous just keeps smiling at your arm.")
    elif choice == "punch":
        a.die("ha ha get rekt (u punched the mayor and his guards turned u into a pancake ahahaha)", arrive)
        return
    else:
        g.bear_bond = g.bear_bond + 1
        a.village_rep = a.village_rep - 1
        print("burr growls. aldous backs off real fast and pretends he meant to do that. the crowd is not thrilled about the bear.")
    g.pause()
    square()


def square():
    print()
    print("thistledown square. a well, a bell tower, and a lot of people pretending not to stare at you.")
    print("you need the temple key to get to the py. the rumors say dorrin the smith has it, or its at the bottom of the mill pond, or the marsh hermit has it. the rumors dont agree (obviously)")
    choice = choose(["forge", "pier", "marsh", "inn"], ["the forge", "the pier", "the reed marsh", "the inn"])
    if choice == "forge":
        forge()
    elif choice == "pier":
        pier()
    elif choice == "marsh":
        marsh()
    else:
        inn()


def inn():
    global paid_directions
    while True:
        print()
        print("the inn is warm and smells like soup. peg the innkeeper wipes a mug and watches you.")
        print("(1) sleep (1 coin)")
        print("(2) ask about the mayor")
        print("(3) ask about the rot")
        print("(4) ask how to find the temple")
        print("(5) leave")
        choice = g.ask(5)
        if choice == 1:
            if a.coins >= 1:
                a.coins = a.coins - 1
                a.hp = 5
                print("you sleep like a rock. hearts back to 5.")
            else:
                print("you have no coins. peg looks offended.")
        elif choice == 2:
            print("\"aldous has been buying lanterns for weeks,\" peg whispers. \"like a LOT of lanterns. go ask dorrin at the forge.\"")
        elif choice == 3:
            print("\"the animals in the marsh are sick,\" peg says. \"black stuff on their skin. old wren the hermit knows more than he says.\"")
        elif choice == 4:
            if paid_directions:
                print("\"i already told you,\" peg says. \"follow the rocks.\"")
            elif a.coins >= 3:
                a.coins = a.coins - 3
                paid_directions = True
                print("you pay 3 coins. peg draws a route on a napkin. its mostly rocks.")
            else:
                print("\"3 coins,\" peg says. you have no coins. she goes back to wiping the mug.")
        else:
            square()
            return


def get_key(message):
    global have_key
    have_key = True
    print()
    print(message)
    print("you have the temple key. then the bell starts ringing and everyone starts screaming. not ideal.")
    g.pause()
    night_attack()


def forge():
    print()
    print("the forge is hot and loud. dorrin the smith has the temple key hanging on his belt and doesnt look like he wants to share it.")
    keys = ["pay", "steal", "leave"]
    texts = ["pay 3 coins", "steal the key", "leave"]
    if a.has_lantern:
        keys.append("lantern")
        texts.append("give him the bent lantern")
    if a.has_axe:
        keys.append("axe")
        texts.append("chop his firewood with the axe")
    choice = choose(keys, texts)
    if choice == "pay":
        if a.coins >= 3:
            a.coins = a.coins - 3
            get_key("you hand over 3 coins. dorrin counts them and gives you the key without looking up.")
        else:
            print("you dont have 3 coins. dorrin hits a piece of metal harder than he needed to.")
            g.pause()
            forge()
    elif choice == "steal":
        a.village_rep = a.village_rep - 2
        print("you grab the key and run. dorrin throws a hammer at u.")
        if a.hurt(2, "ha ha get rekt (u stole from a guy with a hammer ahahaha)", forge):
            return
        get_key("you escape with the key. the whole street saw it.")
    elif choice == "lantern":
        a.village_rep = a.village_rep + 1
        g.aura = g.aura + 50
        get_key("dorrin looks at the bent lantern. \"this one burns clean,\" he says, and trades you the key.")
    elif choice == "axe":
        g.aura = g.aura + 100
        get_key("you chop his whole woodpile in like ten minutes. dorrin is speechless. he gives you the key.")
    else:
        square()


def pier():
    print()
    print("the pier looks over the mill pond. the water is dark and cold and at the bottom theres a key tied to a rotten rope. right there. so close.")
    keys = ["dive", "leave"]
    texts = ["dive for it", "leave"]
    if a.fishing_line:
        keys.append("line")
        texts.append("hook it with fishing line")
    if a.rusty_key:
        keys.append("shed")
        texts.append("open the boat shed with the rusty key")
    choice = choose(keys, texts)
    if choice == "dive":
        print("you jump in. the water is so cold your teeth hurt.")
        if a.hurt(2, "ha ha get rekt (u froze to death in a mill pond ahahaha)", pier):
            return
        get_key("you grab the key and crawl out of the pond.")
    elif choice == "line":
        g.aura = g.aura + 100
        get_key("you cast the fishing line and hook the rope on the first try. fen would be proud.")
    elif choice == "shed":
        g.aura = g.aura + 100
        get_key("the rusty key opens the boat shed. inside is a long hook. you snag the rope with it. nice.")
    else:
        square()


def marsh():
    global bog_done
    print()
    if bog_done == False:
        print("the marsh is all mud and fog. three paths, and only one of them isnt a bog.")
        if g.has_moss:
            print("your moss glows bright on path " + str(safe_path) + ". ok maybe the moss had a point")
        print("(1) left path")
        print("(2) middle path")
        print("(3) right path")
        choice = g.ask(3)
        if choice == safe_path:
            bog_done = True
            print("solid ground the whole way. you reach a reed hut.")
            g.pause()
        else:
            print("you step in the mud and it swallows you up to the knees.")
            if a.hurt(2, "ha ha get rekt (u got swallowed by a bog ahahaha)", marsh):
                return
            print("something drags you back to the start of the bog.")
            g.pause()
            marsh()
            return
    wren()


def wren():
    global wren_wrong, bog_done
    print()
    print("wren the hermit sits in front of his hut next to a goose. the goose looks bad. black stuff on its feathers.")
    print("\"i speak without a mouth and hear without ears,\" wren says. \"what am i?\"")
    keys = ["riddle", "leave"]
    texts = ["answer the riddle", "leave"]
    if a.has_salve:
        keys.append("goose")
        texts.append("heal the goose with the salve")
    choice = choose(keys, texts)
    if choice == "riddle":
        answer = input("your answer: ").lower()
        if "echo" in answer:
            g.aura = g.aura + 100
            get_key("wren grins. \"huh. thats right.\" he hands you the key.")
        else:
            wren_wrong = wren_wrong + 1
            print("wren throws a shoe at your face. wrong.")
            if a.hurt(1, "ha ha get rekt (u got hit in the head by a hermit's shoe ahahaha)", wren):
                return
            if wren_wrong == 3:
                wren_wrong = 0
                bog_done = False
                print("wren throws you out of the marsh. you have to cross the bog again.")
                g.pause()
                square()
            else:
                wren()
    elif choice == "goose":
        a.has_salve = False
        a.knows_rot = True
        g.py_trust = g.py_trust + 1
        a.village_rep = a.village_rep + 1
        get_key("you rub the salve on the goose. the black stuff fades. its the rot. wren cries a little and gives you the key.")
    else:
        square()


def night_attack():
    print()
    print("wolves with black veins under their fur and guys in masks with lanterns are smashing through the gate.")
    if aldous_suspects:
        print("the masks all have the mayors banner stitched on the inside. ok so thats aldous.")
    keys = ["fight", "bell", "hide"]
    texts = ["fight at the gate", "ring the bell harder", "hide in the inn"]
    if g.bear_ally:
        keys.append("burr")
        texts.append("let burr hold the gate")
    if a.has_salve:
        keys.append("salve")
        texts.append("heal a bitten villager with the salve")
    choice = choose(keys, texts)
    if choice == "fight":
        if a.has_axe:
            print("you swing the hunting axe like you were born with it.")
            if a.hurt(1, "ha ha get rekt (u fought a wolf pack and lost ahahaha)", night_attack):
                return
            g.aura = g.aura + 100
            a.village_rep = a.village_rep + 1
        elif g.has_knife:
            print("you fight with the rusty knife. its not a good knife but its a knife.")
            if a.hurt(2, "ha ha get rekt (u fought a wolf pack with a rusty knife ahahaha)", night_attack):
                return
            g.aura = g.aura + 50
        else:
            a.die("ha ha get rekt (u fought a wolf pack with ur bare hands ahahaha)", night_attack)
            return
    elif choice == "bell":
        print("you climb the tower and ring the bell until your arms hurt. the whole village wakes up and runs out with pans and pitchforks.")
        if a.hurt(1, "ha ha get rekt (u got bitten ringing a bell ahahaha)", night_attack):
            return
        a.village_rep = a.village_rep + 2
        g.aura = g.aura + 100
    elif choice == "hide":
        a.village_rep = a.village_rep - 2
        print("you hide under a bed and listen to everything. you live. a house burns down. not great.")
    elif choice == "burr":
        g.bear_bond = g.bear_bond + 2
        a.village_rep = a.village_rep + 1
        print("burr roars and stands in the gate. wolves bounce off of him. he takes a hit for you and looks at you like \"ur welcome\".")
    else:
        a.has_salve = False
        a.knows_rot = True
        a.village_rep = a.village_rep + 2
        g.py_trust = g.py_trust + 1
        print("a bitten villager is on the ground with black veins crawling up her arm. you use the salve and the black stuff fades. that was the rot. its real.")
    g.pause()
    after_attack()


def after_attack():
    print()
    print("aldous walks up holding a lantern like nothing happened. \"calm down everyone, its just wolves,\" he says.")
    if a.village_rep >= 1:
        print("the whole village turns and looks at him. not at you. he stops smiling.")
    else:
        print("the whole village turns and looks at you. oops.")
    g.pause()
    leave_town()


def leave_town():
    print()
    print("time to find the sunken temple.")
    if a.map_a and a.map_b:
        g.aura = g.aura + 50
        print("you put the two map pieces together and read the route. you feel smart (a little)")
    elif g.bear_ally:
        print("burr sniffs the air and starts walking. he knows the way (he is a bear)")
    elif paid_directions:
        print("you follow peg's napkin. the route is mostly rocks.")
    elif a.coins >= 3:
        a.coins = a.coins - 3
        print("you buy directions from peg for 3 coins. she draws the route on your hand.")
    else:
        print("you wander the mountains for a while and get really lost. a kid sees you and points the way for free. you owe him nothing (obviously)")
    g.pause()
    temple_door()


def temple_door():
    print()
    print("the sunken temple is a giant stone door half under a lake. the key fits. the door grinds open into a flooded hallway. you wade in. wet socks. not ideal.")
    if g.bear_trapped:
        print("you hear scratching from a pile of rubble in the hallway. its burr. he took the back way and got stuck.")
        keys = ["leave"]
        texts = ["leave him"]
        if a.has_axe or g.has_knife:
            keys.insert(0, "dig")
            texts.insert(0, "dig him out")
        choice = choose(keys, texts)
        if choice == "dig":
            g.bear_trapped = False
            g.bear_ally = True
            g.bear_bond = g.bear_bond + 2
            g.aura = g.aura + 200
            print("you dig and dig and burr shakes the rocks off. \"took you long enough lil boi,\" he says. he is mad but he comes with you.")
        else:
            g.bear_bond = g.bear_bond - 1
            print("you walk past the rubble. the scratching gets quieter. you feel kinda bad about that.")
    elif g.bear_angry:
        print("burr splashes in behind you. he is still grumpy about the legs thing.")
        choice = choose(["sorry", "away"], ["say sorry", "walk away"])
        if choice == "sorry":
            g.bear_angry = False
            g.bear_bond = g.bear_bond + 1
            print("you say sorry. burr huffs and looks away, but the growling stops.")
        else:
            print("you walk away. he keeps growling.")
    elif g.bear_ally:
        g.bear_bond = g.bear_bond + 1
        print("burr points at a rock next to the door. \"thats my favorite rock,\" he says. you nod. its a good rock.")
    g.pause()
    warden()


def warden():
    print()
    print("a giant stone statue blocks the hallway. its eyes light up. \"who kept watch while the guardian slept?\" it asks.")
    keys = ["fight", "answer", "mark"]
    texts = ["fight it", "answer it", "show your glowing mark"]
    if g.bear_ally:
        keys.append("burr")
        texts.append("let burr talk to it")
    choice = choose(keys, texts)
    if choice == "fight":
        a.die("ha ha get rekt (u punched a statue ahahaha)", warden)
    elif choice == "answer":
        answer = input("your answer: ").lower()
        if "burr" in answer:
            g.aura = g.aura + 100
            print("the statue bows. \"correct,\" it says. you are way too proud of yourself.")
            g.pause()
            mural()
        else:
            print("\"wrong,\" the statue says, and flicks you across the room.")
            if a.hurt(2, "ha ha get rekt (u got flicked to death by a statue ahahaha)", warden):
                return
            g.pause()
            warden()
    elif choice == "mark":
        if g.py_trust >= 3:
            g.py_trust = g.py_trust + 1
            print("your mark glows and the statue kneels. \"guardian,\" it says. you are not sure how u feel about that.")
            g.pause()
            mural()
        else:
            print("the statue doesnt believe the mark. it hits you with a giant stone hand.")
            if a.hurt(2, "ha ha get rekt (u got slapped to death by a statue ahahaha)", warden):
                return
            g.pause()
            warden()
    else:
        g.bear_bond = g.bear_bond + 1
        print("burr walks up and says something low and rumbly. the statue goes quiet and steps aside. \"he is a good bear,\" it says.")
        g.pause()
        mural()


def mural():
    global saw_temple_mural, panels
    while True:
        print()
        print("a huge wall with four carved panels. look at them in any order.")
        print("(1) panel 1")
        print("(2) panel 2")
        print("(3) panel 3")
        print("(4) panel 4")
        print("(5) go on")
        choice = g.ask(5)
        if choice == 5:
            aldous_scene()
            return
        if str(choice) not in panels:
            panels = panels + str(choice)
        if choice == 1:
            print("a thousand years ago the rot crawled out of the ground and ate the whole valley. rude.")
        elif choice == 2:
            print("a guardian makes the py out of a giant snake's scales to hold the rot back. snake gauntlet. makes sense i guess")
        elif choice == 3:
            print("the guardian locks the py in the vault and goes to sleep next to it. a bear sits outside the door, sworn to say nothing. burr. oh.")
        else:
            print("a warning. the py eats anyone who wants it for power instead of for other people. DONT LET ANYONE WEAR THE PY. (the wall scratch from the cave. ok)")
        if len(panels) == 4 and saw_temple_mural == False:
            saw_temple_mural = True
            g.aura = g.aura + 100
            g.py_trust = g.py_trust + 1
            print("you read all four panels. you remember a little more. +100 aura")


def aldous_scene():
    global aldous_spared, aldous_follows
    print()
    print("water splashes behind you. aldous walks in with a lantern. his sleeve is rolled up and his whole arm is black with veins.")
    print("\"hey boy. the py. gimme.\" he sounds scared. not just evil.")
    keys = ["fight", "run"]
    texts = ["fight him", "run for the vault"]
    if saw_temple_mural:
        keys.insert(0, "warn")
        texts.insert(0, "tell him it will eat him")
    if a.has_salve:
        keys.append("salve")
        texts.append("offer him the salve")
    if g.bear_ally:
        keys.append("burr")
        texts.append("let burr tackle him")
    choice = choose(keys, texts)
    if choice == "warn":
        aldous_spared = True
        g.aura = g.aura + 100
        print("you tell him what the wall said. aldous drops his lantern. \"i just wanted it to stop,\" he says.")
    elif choice == "fight":
        if a.has_axe or g.has_knife:
            print("you swing your weapon and he goes down in one hit. he cries. you feel bad.")
            if a.hurt(2, "ha ha get rekt (u fought the mayor and lost ahahaha)", aldous_scene):
                return
            a.village_rep = a.village_rep - 1
        else:
            a.die("ha ha get rekt (u fought the mayor with ur bare hands and he had a lantern ahahaha)", aldous_scene)
            return
    elif choice == "salve":
        a.has_salve = False
        a.knows_rot = True
        aldous_spared = True
        g.py_trust = g.py_trust + 1
        print("you rub the salve on his arm. the black stuff fades a little. he lowers it and cries. \"thanks boy,\" he says.")
    elif choice == "run":
        aldous_follows = True
        print("you run for the vault. aldous splashes after you.")
    else:
        g.bear_bond = g.bear_bond + 1
        print("burr jumps on aldous and pins him to the floor. \"go lil boi,\" burr says. \"ill sit on him.\"")
    g.pause()
    vault()


def vault():
    print()
    print("the vault door grinds open. a round room. the py sits on a stone, a snake-scaled gauntlet, hissing at you. black rot oozes through cracks in the floor.")
    if aldous_follows:
        print("aldous runs past you and lunges for the py.")
        keys = ["tackle", "let"]
        texts = ["tackle him", "let him have it"]
        if saw_temple_mural and a.village_rep >= 1:
            keys.append("talk")
            texts.append("talk him down")
        choice = choose(keys, texts)
        if choice == "tackle":
            print("you tackle him and he hits his head on the pedestal. he is out cold.")
            if a.hurt(2, "ha ha get rekt (u got stomped by the mayor ahahaha)", vault):
                return
        elif choice == "let":
            ending_mayor()
            return
        else:
            g.aura = g.aura + 100
            print("you tell him the village trusts him. the village does not, but you say it anyway. he gives you the py with shaking hands.")
        g.pause()
    final_choice()


def count_conditions():
    n = 0
    if g.py_trust >= 4:
        n = n + 1
    if g.bear_ally or g.bear_bond >= 3:
        n = n + 1
    if a.village_rep >= 1:
        n = n + 1
    if a.knows_rot:
        n = n + 1
    if saw_temple_mural:
        n = n + 1
    return n


def final_choice():
    global asked_py
    while True:
        print()
        print("the py hisses at you. what do you do?")
        keys = ["put", "destroy", "seal", "ask"]
        texts = ["put it on", "destroy it", "seal it again and go back to sleep", "ask the py what it wants"]
        if g.bear_ally and g.bear_bond >= 3:
            keys.append("burr")
            texts.append("give it to burr")
        choice = choose(keys, texts)
        if choice == "put":
            put_on()
            return
        elif choice == "destroy":
            destroy()
            return
        elif choice == "seal":
            ending_sleep()
            return
        elif choice == "burr":
            ending_bear()
            return
        else:
            if asked_py == False:
                asked_py = True
                g.py_trust = g.py_trust + 1
            print("the py hums. \"i can feel " + str(count_conditions()) + " out of 5 things on you,\" it says.")
            print("(it wants trust, a friend, a village that likes you, knowing about the rot, and the wall mural. thanks py)")


def put_on():
    n = count_conditions()
    print()
    print("you slide the py onto your arm. it tightens and the scales start to glow.")
    g.pause()
    if n >= 4:
        ending_true()
    elif n >= 2:
        ending_half()
    else:
        a.die("awahahhahaah bro got clockeddd ahahahaha", final_choice)


def destroy():
    print()
    if a.has_axe:
        print("you swing the hunting axe at the py. it cracks in half.")
    else:
        if a.hurt(2, "ha ha get rekt (u hit the py with a rock until the rot got u ahahaha)", final_choice):
            return
        print("you hit the py with a rock for like a full minute. it cracks in half.")
    g.pause()
    ending_rot()


def ending_true():
    print()
    print("it fits like a glove (obviously). every memory comes back at once. you remember sleeping. you remember promising burr he wouldnt tell you. the rot hisses and gets sealed back into the ground.")
    print("thistledown is fine. nobody even knows what you did. you are fine with that.")
    end_screen("the guardian wakes (true ending)")


def ending_half():
    print()
    print("the rot gets pushed back. but the py fights you the whole time. every day is a fight now. the valley is safe for now. you are not great. but the valley is.")
    end_screen("half synced")


def ending_bear():
    print()
    print("burr puts on the py. he looks at the rot, then at you, then he growls like a very large bear. the rot backs off.")
    print("\"go home guardian,\" burr says. \"i got this.\" you go home. burr is the guardian now. he is a really good one.")
    end_screen("the bear guardian (secret ending)")


def ending_sleep():
    print()
    print("you lock the vault and lie down next to the py. and you sleep. again.")
    print("...")
    print("you wake up in a dark cave with no memory. ahahaha. oh no.")
    g.pause()
    g.wake_up()


def ending_rot():
    print()
    print("the rot pours out of the py. it spreads over the vault, the temple, the lake, and the whole valley. you made a mistake (a big one).")
    end_screen("the rot wins")


def ending_mayor():
    print()
    print("aldous puts on the py. it fits for about one second. then it eats him. you just stand there. nice job (not)")
    end_screen("the mayor's hand")


def end_screen(name):
    print()
    print("THE END")
    print("ending: " + name)
    print("final aura:", g.aura)
    if g.aura < 0:
        print("rank: negative aura. skill issue")
    elif g.aura < 400:
        print("rank: mid")
    elif g.aura < 800:
        print("rank: decent aura")
    else:
        print("rank: max aura")
