

class Node:
    def __init__(self, val, index):
        self.val = val
        self.index = index
        self.next = None

class Stack:
    def __init__(self):
        self.head = Node("head", -1)  # dummy head node
        self.size = 0

    def getSize(self):
        return self.size
    
    def isEmpty(self):
        return self.size == 0
    
    def push(self, val, index):
        temp = Node(val, index)
        temp.next = self.head.next
        self.head.next = temp
        self.size += 1
    
    def pop(self):
        if self.isEmpty():
            print("Stack is empty")
            return None
        remove = self.head.next
        self.head.next = self.head.next.next
        self.size -= 1
        return remove
    
    def peek(self):
        if self.isEmpty():
            print("Stack is empty")
            return None
        return self.head.next

def nextGreater(givenNums):
    ans = [-1] * len(givenNums)
    mystack = Stack()

    for i in range(len(givenNums)):
        # Compare with top of stack
        while not mystack.isEmpty() and givenNums[i] > mystack.peek().val:
            remove = mystack.pop()
            ans[remove.index] = givenNums[i]
        
        # Push current element with its index
        mystack.push(givenNums[i], i)

    return ans

# Test
givenNums = [1, 10, 30, 2, 5]
print(nextGreater(givenNums))  # [10, 30, -1, 5, -1]