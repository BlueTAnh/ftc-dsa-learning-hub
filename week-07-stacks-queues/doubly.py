class Node:
    def __init__(self, val, prev=None, next=None):
        self.val = val

class DoublyLL:
    def __init__(self, head, tail):
        self.head = None
        self.tail = None

    def insert_head(self, val):
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node

    def remove_node(self, node):
        if self.head is None:
            return
        if self.head == node:
            self.head = self.head.next
            if self.head:
                self.head.prev = None
            else: 
                self.tail = None

        curr = self.head
        while curr.next and curr != node:
            curr = curr.next
        curr.prev.next = curr.next
        curr.next.prev = curr.prev

        if self.tail is None:
            return
        if self.tail == node:
            self.tail = self.tail.prev
            if self.tail:
                self.tail.next = None
            else:
                self.head = None

    def remove_node(self, node):
        if node.prev:
            node.prev.next = node.next
        else:
            node.next.prev = None
        if node.next:
            node.next.prev = node.prev
        else:
            node.prev.next = None

    def remove(self, target):
        curr = self.head
        while curr:
            if curr.val != target:
                curr = curr.next
            else:
                self.remove_node(curr)
        
