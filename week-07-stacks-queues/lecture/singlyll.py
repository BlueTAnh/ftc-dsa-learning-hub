class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

class SinglyLL:
    def __init__(self):
        self.head = None

    def display(self):
        curr = self.head
        while curr:
            print(curr.val, " --> ")
            curr = curr.next

    def search(self, target):
        curr = self.head
        while curr:
            if curr.val == target:
                return True
            curr = curr.next
        return False

    def insert_head(self, val):
        new_node = Node(val)
        new_node.next = self.head
        self.head = new_node

    def insert_tail(self, val):
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    def insert_after(self, target, val):
        new_node = Node(val)
        curr = self.head
        while curr != target and curr.next:
            curr = curr.next
        new_node.next = curr.next
        curr.next = new_node

    def remove_head(self):
        if self.head:
            self.head = self.head.next

    def remove_value(self, val):
        if self.head is None:
            return
        if self.head.val == val:
            self.remove_head()
        prev, curr = self.head, self.head.next
        while curr.next:
            if curr.val == val:
                prev.next = curr.next
            else:
                prev = curr
            curr = curr.next
