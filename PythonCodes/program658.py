
def CountVowels(data):
    iCount = 0
    pattern = "aeiouAEIOU"

    for ch in data:
        if(ch in pattern):
            iCount += 1

    return iCount
            


def main():
    print("Enter string :")
    str = input()

    iRet = CountVowels(str)

    print(f"Frequncy of a in {str} is {iRet}")
    
       
if __name__ == "__main__":
    main()