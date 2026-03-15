b_current_node = tail
end_node = tail
print(b_current_node.data, end='->')
b_current_node = b_current_node.prev
while b_current_node != end_node:
    print(b_current_node.data, end='->')
    b_current_node = b_current_node.prev