def CheckPerfect(iNo):
    iSum = 0

    for i in range(1,(iNo//2)+1):
        if((iNo % i) == 0):
            iSum += 1
    if(iSum == iNo):
        return True
    else:
        return False  

def main():
    print("Enter Number : ")
    iValue = int(input())

    bRet = CheckPerfect(iValue)
    if(bRet == True):
        print(f"{iValue} is Perfect Number")
    else:
        print(f"{iValue} is Perfect Number")


if __name__ == "__main__":
    main()
