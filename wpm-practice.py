import time
import random
import os

text_file = open("1kwords.txt", "r")
#game 1: Typing warmup (Missing typing errors, only timers + wpm rn, in progress in scratchfile.)
# game 2 speedtype alphabet
# game 3 playground - top 1000 words

#only displays when starting program first time
print("Hi there! What game would you like to play? ")
#loop so program doesnt end after we finish.
while True:
    #instructions
    print("1: Typing warmup, 7 different sentences randomized for you to warm up!")
    print("2: Speedtype the alphabet! how fast can you finish it without any wrongful inputs?")
    print("3: Playground - 1000 of the most popular words in english for practice. no timer, no wpm, no stress!")
    print("q: quits out of the program")
    #input variable to read what user wants to do
    startgame = input("Your choice:")

#typing warmup game
    def typing_warmup():
        # clear console before typing in windows
        _ = os.system("cls" if os.name == "nt" else "clear")
        #sentences from google
        sentences = [
            "The quick brown fox jumps over the lazy dog",
            "Pack my box with five dozen liquor jugs",
            "How razorback-jumping frogs can level six piqued gymnasts",
            "The five boxing wizards jump quickly",
            "Crazy Fredrick bought many very exquisite opal jewels",
            "The early bird catches the worm, but the second mouse gets the cheese.",
            "If you want to go fast, go alone; if you want to go far, go together"

        ]
        #randomized the sentences
        sentence = random.choice(sentences)
        #prints a randomized sentence
        print(f"Sentence: {sentence}")

    #
    #combine into a func() maybe
        input("press enter when you're ready, you can start typing after pressing enter.")
        #timer starts
        start_time = time.time()
        #input of the user
        user_input = input("type here: ")
        #timer stops
        end_time = time.time()
        #time and WPM calculator
        time_token = end_time - start_time
        wpm = len(user_input.split()) / (time_token / 60)
        #rounds our time and wpm into int instead of float.
        wpmrounder = round(wpm)
        timerounder = round(time_token)
        if user_input != sentence:
            print("incorrect inputs, try again!")
        else:
            # prints results
            print("Nice! You got all of the letters right! ")
            print("Results: ")
            print("Time taken:", timerounder, "seconds")
            print("Words Per Minute:", wpmrounder)
            time.sleep(1)

#speedtypingalphabet game
    def speedtypingalphabet():
        # clear console before typing in windows
        _ = os.system("cls" if os.name == "nt" else "clear")
        print("Speedtype the alphabet!")
        input("press enter when you're ready, you can start typing after pressing enter.")


    #same as before
        start_time = time.time()
        user_input = input("type here: ")
        end_time = time.time()
        #fix so that its only first 4 digits of our float
        #e.g 1.234 not 1.43784739847298
        time_token = end_time - start_time
        #makes sure the user input the correct alphabet
        if user_input != "abcdefghijklmnopqrstuvwxyz":
            print("wrong inputs, try again!")
            print(f"Copium timer: ", time_token, "seconds")
        else:
            print("Sick! You got all of the letters right! ")
            print("Time taken:", time_token, "seconds")
        time.sleep(1)

    def playground():
        while True:
            _ = os.system("cls" if os.name == "nt" else "clear")
            listofwords = random.choice(open("1kwords.txt").readlines())
            print("Use enter when you've finished writing")
            print("use " "q " "to go back to the menu")
            print(f"{listofwords}")
            user_input = input("type here: ")
            _ = os.system("cls" if os.name == "nt" else "clear")
            if user_input == "q":
                break


#choice for the loop
    if startgame == str("1"):
        typing_warmup()
    elif startgame == str("2"):
        speedtypingalphabet()
    elif startgame == str("3"):
        playground()
    elif startgame == "q":
        break
