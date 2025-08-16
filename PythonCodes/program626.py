
def CountEvenDigit(iNo):
    iCount = 0
    iDigit = 0

    while(iNo != 0):
        iDigit = iNo % 10
        if(iDigit % 2 == 0):
            iCount = iCount + 1
        iNo = iNo // 10       #if // is not given than the value can be in decimal format
    return iCount

def main():
    print("Enter Number")
    iValue = int(input())

    iRet = 0
    iRet = CountEvenDigit(iValue)

    print(f"Number of Even Digit in {iValue} are : {iRet}")

if __name__ == "__main__":
    main()
