# Linked List Operation -> Traversal, Delete, Add
# Doubly Circular Linked List
class Linked_List_03:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None



# Add new node beginning of the linked list
def add_node_beginning(data, head, tail):
    new_node = Linked_List_03(data)
    new_node.next = head
    new_node.prev = tail
    head.prev = new_node
    tail.next = new_node
    return new_node

# Add node ending of the linked list
def add_node_endning(data, tail, head):
    new_node = Linked_List_03(data)
    new_node.next = head
    new_node.prev = tail
    head.prev = new_node
    tail.next = new_node
    return new_node

# Add a new node in a specific position in the linked list
def add_node_specific_postion(data, position, head, tail):
    new_node = Linked_List_03(data)
    if position == 1:
        new_node.next = head
        new_node.prev = tail
        head.prev = new_node
        tail.next = new_node
        head = new_node
        tail = tail
        return head, tail
    
    current_node = head
    indx = 1
    while current_node.next != head and indx < position-1:
        current_node = current_node.next
        indx += 1
    
    # Insert at the end
    if current_node.next == head:
        new_node.next = head
        new_node.prev = current_node
        current_node.next = new_node
        head = head
        tail = new_node
        return head, tail
    
    new_node.next = current_node
    new_node.prev = current_node.prev
    current_node.prev = new_node
    


Node_1 = Linked_List_03(10)
Node_2 = Linked_List_03(20)
Node_3 = Linked_List_03(30)
Node_4 = Linked_List_03(40)
Node_5 = Linked_List_03(50)

Node_1.next = Node_2
Node_1.prev = Node_5
Node_2.next = Node_3
Node_2.prev = Node_1
Node_3.next = Node_4
Node_3.prev = Node_2
Node_4.next = Node_5
Node_4.prev = Node_3
Node_5.next = Node_1
Node_5.prev = Node_4

# Assign initial head and tail node
head = Node_1
tail = Node_5

# Add new node
# head = add_node_beginning(70, head, tail)
# head = add_node_beginning(69, head, tail)
# tail = add_node_endning(77, tail, head)
# tail = add_node_endning(33, tail, head)


# Forward Traverse
# current_node = head
# start_node = head
# print(current_node.data, end='->')
# current_node = current_node.next
# while current_node != start_node:
#     print(current_node.data, end='->')
#     current_node = current_node.next

# print('\n')

# Add new node
# tail = add_node_endning(77, tail, head)
# tail = add_node_endning(33, tail, head)


# Backward Traverse
# b_current_node = tail
# end_node = tail
# print(b_current_node.data, end='->')
# b_current_node = b_current_node.prev
# while b_current_node != end_node:
#     print(b_current_node.data, end='->')
#     b_current_node = b_current_node.prev


# Insert a node in a specific position in linked list







