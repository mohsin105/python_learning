def talk(sentence):
    def say(word):
        print(word)

    words=sentence.split(" ")
    for word in words:
        say(word)

# talk("I am learning nested function in python ")

def counting():
    count=0

    def incerement():
        nonlocal count #nonlocal is used to access the variable of outer function. 
        count=count+1
        print(count)
    
    incerement() #called inside counting()

counting()