def SumFactor(iNo):
    iSum = 0

    print(f"Factors of {iNo} are : ")
    for i in range(1,(iNo//2)+1):
        if((iNo % i) == 0):
            iSum += 1
    return iSum
            

      

def main():
    print("Enter Number : ")
    iValue = int(input())

    iRet = SumFactor(iValue)
    print(f"Summation of factor of {iValue} is : {iRet}")

if __name__ == "__main__":
    main()



























#Sequnce of Datatype - Dictonary,topple,list