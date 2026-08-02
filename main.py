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
                # Delete head
                if prev == None:
                    self.head = curr.next
                    return
                # Delete tail
                if curr.next == None:
                    self.tail = prev
                    prev.next = None
                    return
                curr = curr.next
                prev.next = curr
            else:
                prev = curr
                curr = curr.next

        return "Value not found"

ll = LinkedList()

print("--- Test 1: Append to empty list ---")
ll.append(10)
ll.print() 
# Expect: 10
# Check: Is ll.head.val == 10? Is ll.tail.val == 10?

print("\n--- Test 2: Append second element ---")
ll.append(20)
ll.print() 
# Expect: 10, then 20

print("\n--- Test 3: Prepend onto multi-element list ---")
ll.prepend(5)
ll.print() 
# Expect: 5, then 10, then 20

print("\n--- Test 4: Verify tail integrity ---")
print("Head val:", ll.head.val) # Expect: 5
print("Tail val:", ll.tail.val) # Expect: 20