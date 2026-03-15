"""
    Implementation of stack using list/array
"""

class Stack_01:
    def __init__(self, cap):
        self.cap = cap
        self.top = -1
        self.stack = []
    
    def isEmpty(self):
        return self.top < 0
    
    def isFull(self):
        return self.top >= self.cap
    
    def push(self, item):
        if self.isFull():
            print("Stack is overflow")
        else:
            self.stack.append(item)
            self.top += 1
            print(f"{item} push in the stack successfully done")
    
    def pop(self):
        if self.isEmpty():
            print("Stack is underflow")
        else:
            self.stack.pop()
            self.top -= 1
            print(f"Item pop in the successfully done")
    
    def peek(self):
        if self.top >= 0:
            print(f"{self.stack[self.top]} is the top item in the stack")
        else:
            print("The stack is empty, so there is no top element")


obj = Stack_01(5)
obj.pop()
obj.push(10)
obj.push(20)
obj.push(30)
obj.push(40)
obj.push(50)
obj.peek()
obj.pop()
obj.peek()