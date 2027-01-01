def checkvowel(cha):
    if cha == 'a' or cha == 'e' or cha == 'i' or cha ==  'o' or cha ==  'u' or cha ==  'A' or  cha == 'E' or  cha == 'I' or cha ==  'O' or cha == 'U' :
        print("Vowel")
    else:
        print("Consonant")

def main ():
    ch = input("Enter a character ")
    checkvowel(ch)

if __name__ == "__main__":
    main()
