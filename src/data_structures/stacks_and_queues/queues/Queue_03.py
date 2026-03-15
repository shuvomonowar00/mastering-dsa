# Implementation of circular queue using array/list

class Queue_03:
    def __init__(self, size):
        self.queue = [None]*size
        self.size = size
        self.front = -1
        self.rear = -1

    # Check that queue is emptly or not
    def isEmpty(self):
        return self.front == -1
    
    # Check that queue is full or not
    def isFull(self):
        return (self.rear+1) % self.size == self.front
    
    # Enqueue item in the queue
    def enqueue(self, data):
        if self.isFull():
            print("The queue is overflow")
            return
        if self.isEmpty():
            self.front = self.rear = 0
        else:
            self.rear = (self.rear+1)%self.size
        self.queue[self.rear] = data
        print(f"Item {self.queue[self.rear]} is enqueued in the queue successfully")

    # Dequeue item from the queue
    def dequeue(self):
        item = None
        if self.isEmpty():
            print("The queue is underflow")
            return
        item = self.queue[self.front]
        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front+1)%self.size
        print(f"Item {item} is dequeued from the queue successfully")

    # Return peek or top item
    def peek(self):
        if self.isEmpty():
            print("The queue is underflow")
            return
        print(f"The top item in the queue is {self.queue[self.front]}")

    # Display the queue
    def display(self):
        if self.isEmpty():
            print("The queue is empty")
            return
        print("Display the queue: ", end='')
        i = self.front
        while True:
            print(self.queue[i], end=' ')
            if i == self.rear:
                break
            i = (i+1)%self.size
        print()


# Object creation
obj1 = Queue_03(10)
obj1.enqueue(10)
obj1.enqueue(20)
obj1.enqueue(30)
obj1.enqueue(40)
obj1.enqueue(50)
obj1.display()
obj1.dequeue()
obj1.dequeue()
obj1.display()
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
obj1.display()


        


        
