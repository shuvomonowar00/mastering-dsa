# Implementation of simple queue using array/list

class Queue_01:
    def __init__(self):
        self.list = []
    
    # Add item in the queue
    def enqueue(self, data):
        self.list.append(data)
        print(f"New item added in the list: {data}")

    # The list is empty or not
    def isEmpty(self):
        return not bool(self.list)
    
    # Remove item from the queue
    def dequeue(self):
        if self.isEmpty():
            print("The list is underflow")
        else:  
            top = self.list[0]
            self.list.pop(0)
            print(f"The top item is dequeued from the list: {top}")
    
    # Return peek or top item
    def peek(self):
        if self.isEmpty():
            print("The list is underflow")
        else:
            print(f"The top item in the list: {self.list[0]}")


# Object creation
obj1 = Queue_01()
obj1.enqueue(10)
obj1.enqueue(20)
obj1.enqueue(30)
obj1.enqueue(40)
obj1.enqueue(50)
print(obj1.list)
obj1.dequeue()
obj1.dequeue()
print(obj1.list)
obj1.peek()

    

