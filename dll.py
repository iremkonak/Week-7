class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class Dll:
    def __init__(self):
        self.head = None
        self.tail = None

    def basaekle(self, yeni):
        yeni = Node(yeni)
        if self.tail is None:
            self.head = yeni
            self.tail = yeni
        else:
            yeni.ileri = self.head
            self.head.prev = yeni
            self.head = yeni

    def sonaekle(self, yeni):
        yeni = Node(yeni)
        if self.head is None:
            self.head = yeni
            self.tail = yeni
        else:
            self.tail.ileri = yeni
            yeni.prev = self.tail
            self.tail = yeni

    def gez(self):
        tmp = self.tail
        while tmp != None:
            print(tmp.data,"<--------------", end="")
            tmp = tmp.prev


n1=Node(9)
n2=Node(7)
n3=Node(6)
n4=Node(5)
n5=Node(3)

Dll1 = Dll()
Dll1.basaekle(n1)
Dll1.sonaekle(n2)
Dll1.sonaekle(n3)
Dll1.sonaekle(n4)
Dll1.sonaekle(n5)
Dll1.gez()









