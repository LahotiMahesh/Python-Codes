def Maximum(Brr):

    iMax = 0

    for no in Brr:
        if(no < iMax):
            iMax = no

    return iMax
        

def main():
    print("Enter the Number of Element :")
    iLength = int(input())

    Arr = []

    print("Please enter the Element :")

    for i in range(1,iLength+1):
        no = int(input())
        Arr.append(no)

    iRet = Maximum(Arr)

    print(f"Maximum of all element : {iRet}")
      
   
if __name__ == "__main__":
    main()