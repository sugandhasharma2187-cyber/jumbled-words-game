import random
words1=["team","play","work","card","book","girl","boy"]
words2=["table","bottle","light","python","gummies"]
words3=["intense","bracelet","container","message","laptop"]
words4=["painting","activities","conversation","shakespeare","history"]
words5=["awkward","photosythesis","respiration","rythm","dictionary","machine"]
def jumble_word(words):
    word=random.choice(words)
    wordlist=list(word)
    random.shuffle(wordlist)
    jumbled="".join(wordlist)
    return word,jumbled
def get_hint(word):
    return "the fist letter of the word is "+word[0]
def play_game():
    score=0
    round=1
    while round<6:
        if round==1:
            word,jumbled=jumble_word(words1)
        elif round==2:
            word,jumbled=jumble_word(words2)
        elif round==3:
            word,jumbled=jumble_word(words3)
        elif round==4:
            word,jumbled=jumble_word(words4)
        elif round==5:
            word,jumbled=jumble_word(words5)
        print("round: ",round)
        print("jumbled word: "+jumbled)
        hint=input("do you want a hint y/n: ")
        if hint=="y":
            print (get_hint(word))
        user=input("enter the correct word: ")
        if user==word:
            print("correct!")
            score+=1
        else:
            print("wrong guess,the correct word is "+word)
        round=round+1
    print("game over")
    print("final score: ",score,"/5")
play_game()
            

