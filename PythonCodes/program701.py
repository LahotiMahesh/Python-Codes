class Node:
    def __init__(self,No):
        self.data = No
        self.next = None

class SinglyLL:
    def __init__(self):
        self.first = None
        self.iCount = 0

#################################################################################
    def InsertFirst(self,No):
        newn = Node(No)
        if(self.first == None):    #LL is Empty
            self.first = newn
        else:
            newn.next = self.first
            self.first = newn

        self.iCount = self.iCount + 1

################################################################################

    def InsertLast(self,No):
        newn = Node(No)
        temp = self.first
        if(self.first == None):    #LL is Empty
            self.first = newn
        else:
            while(temp.next != None):
                temp= temp.next

            temp.next = newn

        self.iCount = self.iCount + 1

################################################################################


    def Display(self):
        temp = self.first

        while(temp != None):
            print(f"| {temp.data} | -> ",end ="")
            temp = temp.next

        print("None")

################################################################################

    def Count(self):
        return self.iCount

################################################################################

    def DeleteFirst(self):
        if(self.first == None):
            return
        else:
            temp = self.first
            self.first = self.first.next
            del temp

            self.iCount = self.iCount - 1

################################################################################


    def DeleteLast(self):
        if(self.first == None):    # LL is Empty
            return
        elif(self.first.next == None):   #LL contains atleast one Node
            del self.first
            self.first = None
        else:  
            temp = self.first                       # LL contains more than 1 node
            while(temp.next.next != None):
                temp = temp.next
            del temp.next
            temp.next = None

            self.iCount = self.iCount - 1

################################################################################

    def InsertAtpos(self,No,pos):

        if(pos < 1 or pos > self.iCount + 1):
            print("Invalid Position")
            return

        if(pos == 1):
            self.InsertFirst(No)
        elif(pos == (self.iCount + 1)):
            self.InsertLast(No)
        else:
            newn = Node(No)
            temp = self.first

            for i in range(1,pos - 1,1):
                temp = temp.next

            newn.next = temp.next
            temp.next = newn

            self.iCount = self.iCount + 1

################################################################################
    def DeleteAtpos(self,pos):

        if(pos < 1 or pos > self.iCount):
            print("Invalid Position")
            return

        if(pos == 1):
            self.DeleteFirst()
        elif(pos == (self.iCount)):
            self.DeleteLast()
        else:           
            temp = self.first

            for i in range(1,pos - 1,1):
                temp = temp.next

            target = temp.next

            temp.next = target.next
            del target

            self.iCount = self.iCount - 1

################################################################################


def main():
    print("Demonstarction of Singly Linear Linked List")
    
    sobj = SinglyLL()

    sobj.InsertFirst(51)
    sobj.InsertFirst(21)
    sobj.InsertFirst(11)
    
    sobj.InsertLast(101)
    sobj.InsertLast(111)
    sobj.InsertLast(121)

    sobj.Display()
    iRet = sobj.Count()
    print(f"Number of Linked List are : {iRet}")

    sobj.InsertAtpos(105,5)
   
    sobj.Display()
    iRet = sobj.Count()
    print(f"Number of Linked List are : {iRet}")

    sobj.DeleteAtpos(5)
   
    sobj.Display()
    iRet = sobj.Count()
    print(f"Number of Linked List are : {iRet}")

if __name__ == "__main__":
    main()