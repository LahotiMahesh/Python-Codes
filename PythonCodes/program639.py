def main():
   print("Enter the Number of Element :")
   iLength = int(input())

   Arr = []

   print("Please Nter the Element :")

   for i in range(1,iLength+1):
    no = int(input())
    Arr.append(no)

    print(Arr)  
    
if __name__ == "__main__":
    main()