class Demo:
    def __init__(self):               #self is like this keyword and inside init is a method
        print("Inside constructor")
    

def main():
    print("Inside main")

    obj1 = Demo()
    obj2 = Demo()


if __name__ == "__main__":
    main()