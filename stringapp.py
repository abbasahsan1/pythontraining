wordlist = ["apple", "bananaz", "cherry"]
letterlist = []



def main():
    for word in wordlist:
        for letter in word:
            if letter not in letterlist:
                letterlist.append(letter)
    print("Letters in all words:", letterlist , "count of letters distinct"  , len(letterlist))


main()



