# Optimize simple queue O(1) from O(n)
# Implementation of simple queue using array/list

class Queue_02:
    def __init__(self, size):
        self.queue = [None]*size
        self.size = size
        self.front = -1
        self.rear = -1
    
    # The list is empty or not
    def isEmpty(self):
        if self.front < 0:
            return True
        return False
    
    # Check that the queue is full or not
    def isFull(self):
        if self.rear+1 == self.size:
            return True
        return False
    
    # Add an new item in the queue
    def enqueue(self, data):
        if self.isFull():
            print("The queue is overflow")
            return
        if self.front == -1:
            self.front += 1
        self.rear += 1
        self.queue[self.rear] = data
        print(f"The new data {data} is successfully enqueue in the queue")
        
    # Remove item from the queue
    def dequeue(self):
        if self.isEmpty():
            print("The queue is underflow")
        elif self.front == self.rear:
            top_item = self.queue[self.front]
            self.queue[self.front] = None
            self.front = self.rear = -1
            print(f"The top data {top_item} is successfully dequeue from the queue")
        else:
            top_item = self.queue[self.front]
            self.queue[self.front] = None
            self.front += 1
            print(f"The top data {top_item} is successfully dequeue from the queue")
    
    # Return peek or top item
    def peek(self):
        if self.isEmpty():
            print("The queue is underflow")
            return
        print(f"The top item in the list is {self.queue[self.front]}")

    # Display the queue
    def display(self):
        if self.isEmpty():
            print("The queue is underflow")
            return
        print("Display the queue: ")
        i = self.front
        while True:
            print(self.queue[i], end=' ')
            if i == self.rear:
                break
            i = (i+1)%self.size
        print()



# Object creation
obj1 = Queue_02(10)
obj1.enqueue(10)
obj1.enqueue(20)
obj1.enqueue(30)
obj1.enqueue(40)
obj1.enqueue(50)
print(obj1.queue)
obj1.dequeue()
obj1.dequeue()
print(obj1.queue)
obj1.peek()
obj1.enqueue(10)
obj1.enqueue(20)
obj1.enqueue(30)
obj1.enqueue(40)
obj1.enqueue(50)
obj1.enqueue(10)
obj1.enqueue(20)
obj1.enqueue(30)
obj1.enqueue(40)
obj1.enqueue(50)
print(obj1.queue)

    

