class Node:
    """
    Basic unit of the Circular Doubly Linked List.
    """
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class CircularDoublyLinkedList:
    """
    Logical structure to manage the circular movement of clock hands.
    """
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        """
        Adds a new node to the end of the circular list.
        """
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            new_node.next = self.head
            new_node.prev = self.head
        else:
            last = self.head.prev
            last.next = new_node
            new_node.prev = last
            new_node.next = self.head
            self.head.prev = new_node

    def find_node(self, target_data):
        """
        Locates a node by its data value.
        """
        if not self.head:
            return None
        current = self.head
        while True:
            if current.data == target_data:
                return current
            current = current.next
            if current == self.head:
                break
        return None
