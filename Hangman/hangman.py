import drawing
import random

# randomly choosing word from words.txt 
file = open("words.txt", "r")
words = file.readlines()
file.close()
word=random.choice(words)
hidden_word=word.strip("\n")

print()
user=input("Enter your name: ")
print(f"Hello {user}!")
print("Welcome To the Hangman Game.")
print(drawing.lst[0])
print("*******************************************************************************")
print("Here You have to guess a secret hidden word.You have 6 incorrect attempts.\nOnce your Attempts are over and if you could not guess correct word You Lose!")
print("If You guess correct word.You will win.")
print("This is the word.")

# showing dashes in word
for i in range(len(hidden_word)):
    print("_",end="")
attempts=6
guessed_letters=set()

# Game Starting
print("\n\nGame Starts Now.")
while(True):
    str1=""
    ch=input("Guess letter:")
    # input validation
    if(len(ch)!=1):
        print("Invalid Input.Enter Correct single lowercase character.")
        continue
    if(not ch.isalpha()):
        print("Invalid Input.Enter correct single lowercase character:")
        continue 
    if(ord(ch)>=65 and ord(ch)<=90):
        ch=chr(ord(ch)+32)
    
    # checking the character
    if ch not in hidden_word and ch not in guessed_letters:
        attempts=attempts-1

    if ch not in guessed_letters:
       guessed_letters.add(ch)

    for a in hidden_word:
        if a in guessed_letters:
            str1=str1+a
        else:
            str1=str1+"_"

    # for printing correct letters found and what is still missing 
    print(str1)
    
    # For showing Hangman
    if  attempts>0:
        print("Guess again.")
        print("Attempts left=>",attempts)
    if attempts==6:
        print(drawing.lst[0])
    elif attempts==5:
        print(drawing.lst[1])
    elif attempts==4:
        print(drawing.lst[2])
    elif attempts==3:
        print(drawing.lst[3])
    elif attempts==2:
        print(drawing.lst[4])
    elif attempts==1:
        print(drawing.lst[5])
    elif attempts==0:
        print(drawing.lst[6])

    # For losing
    if attempts==0 and str1!=hidden_word:
        print("================================================================")
        print("                  Game Over!                 ")
        print("================================================================")
        print("Hidden Word: ",hidden_word)
        print("Better Luck Next Time.")
        break

    # For Victory
    if str1==hidden_word:
        print("================================================================")
        print("                  You Won!                 ")
        print("================================================================")
        print("Hidden Word: ",hidden_word)
        print("Congratulations.")
        break
    
 
        