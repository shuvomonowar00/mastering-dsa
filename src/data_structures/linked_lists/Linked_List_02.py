# Implementation of doubly linked list


class LinkedList02:
    def __init__(self, data):
        self.data = data
        self.head = None
        self.tail = None


Node_1 = LinkedList02(10)
Node_2 = LinkedList02(20)
Node_3 = LinkedList02(30)
Node_4 = LinkedList02(40)
Node_5 = LinkedList02(50)

Node_1.head = None
Node_1.tail = Node_2
Node_2.head = Node_1
Node_2.tail = Node_3
Node_3.head = Node_2
Node_3.tail = Node_4
Node_4.head = Node_3
Node_4.tail = Node_5
Node_5.head = Node_4
Node_5.tail = None

# Forward Iteration


