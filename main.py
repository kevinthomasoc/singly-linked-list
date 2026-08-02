# Singly Liked list implementation by Kevin Thomas
class Node():
    def __init__(self, val):
        self.val = val
        self.next = None


class LinkedList():
    def __init__(self):
        self.head = None
        self.tail = None

    def prepend(self, val):
        newNode = Node(val)
        newNode.next = self.head
        self.head = newNode
        if self.tail == None:
            self.tail = self.head
        return self.head

    def append(self, val):
        if self.tail == None:
            self.prepend(val)
            return
        self.tail.next = Node(val)
        self.tail = self.tail.next
        return self.tail

    def print(self):
        curr = self.head
        while curr != None:
            print(curr.val)
            curr = curr.next

    def find(self, val) -> bool:
        curr = self.head
        while curr != None:
            if curr.val == val:
                return True
            curr = curr.next
        return False


    def delete(self, val) -> str:
        prev = None
        curr = self.head
        while curr != None:
            if curr.val == val:
                if self.head == self.tail:
                    self.head, self.tail = None, None
                    return
                # Delete head
                if prev == None:
                    self.head = curr.next
                    return
                # Delete tail
                if curr.next == None:
                    self.tail = prev
                    prev.next = None
                    return
                # Middle node
                curr = curr.next
                prev.next = curr
                return 
            else:
                prev = curr
                curr = curr.next

        return "Value not found"
