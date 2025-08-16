
def Replace(data):
        
    i = 0

    for i in range(len(data)):
        if(data[i] == 'a'):
            data[i] = '_'        #error
                        
    return output
            
def main():
    print("Enter string :")
    str = input()

    Replace(str)

    print(f"Frequncy of a in is {str}")
    
       
if __name__ == "__main__":
    main()