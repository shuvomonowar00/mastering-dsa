# Implementation of singly linked list

class LinkedList01:
    def __init__(self, data):
        self.data = data
        self.next = None


node1 = LinkedList01(10)
node2 = LinkedList01(20)
node3 = LinkedList01(30)
node4 = LinkedList01(40)
node5 = LinkedList01(50)

node1.next = node2
node2.next = node3
node3.next = node4
node4.next = None

current_node = node1
while current_node:
    print(current_node.data, end='=>')
    current_node = current_node.next
print('null')

