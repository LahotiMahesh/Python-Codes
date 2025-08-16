def Reverse(iNo):
    iDigit = 0
    iCount = 0

    while(iNo != 0):
        iDigit = iNo % 10
        if(iDigit == 5):
            iCount = iCount + 1
        iNo = iNo // 10

    return iCount

def main():
    print("Enter Number")
    iValue = int(input())

    iRet = Reverse(iValue)
    print(f"Reverse Number of {iValue} is : {iRet}")


if __name__ == "__main__":
    main()
