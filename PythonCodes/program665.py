
def strUpr(data):
    output = ""   
    i = 0

    for ch in data:
        if(ch >= 'a' and ch <= 'z'):
            output = output + (ch - 32)      #error
        else:
            output = output + ch 

                               
    return output
            
def main():
    print("Enter string :")
    str = input()

    strX = strUpr(str)

    print(f"Frequncy of a in is {strX}")
    
       
if __name__ == "__main__":
    main()