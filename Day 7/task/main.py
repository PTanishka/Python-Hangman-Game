# word_list = ["aardvark", "baboon", "camel"]

# TODO-1 - Randomly choose a word from the word_list and assign it to a variable called chosen_word. Then print it.

# TODO-2 - Ask the user to guess a letter and assign their answer to a variable called guess. Make guess lowercase.

# TODO-3 - Check if the letter the user guessed (guess) is one of the letters in the chosen_word. Print "Right" if it
#  is, "Wrong" if it's not.
import random
word_list=['Kiran','Hiran','Karan']
s=random.choice(word_list).lower()
l=5
lis=[]
dic={}
for i in s:
    if i in dic:
        dic[i]+=1
    else:
        dic[i]=1
while l>0:
    x=input().lower()
    if x in lis:
            print(f"You've already guessed it,{l} lives remaining ")

    elif x in s:
            k = dic[x]
            for i in range(k):
                lis.append(x)
            print(lis)
            if len(lis) == len(s):
                print("You Won")
                break

    else:
        l=l-1
        if l==0:
            print(f"Oops!Lives Done!The word is {s}")
            break
        else:
            print(lis)
            print(f"Try again {l} lives remaining ")