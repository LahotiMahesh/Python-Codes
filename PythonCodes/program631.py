def DisplayFactor(iNo):
    print(f"Factors of {iNo} are : ")
    for i in range(1,(iNo//2)+1):
        if((iNo % i) == 0):
            print(i)

      

def main():
    print("Enter Number : ")
    iValue = int(input())

    DisplayFactor(iValue)

if __name__ == "__main__":
    main()



























#Sequnce of Datatype - Dictonary,topple,list