class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def traverse(self):
        values = []
        current = self.head

        while current:
            values.append(current.value)
            current = current.next

        return values

    def insert_beginning(self, value):
        node = Node(value)
        node.next = self.head
        self.head = node

    def insert_end(self, value):
        node = Node(value)

        if self.head is None:
            self.head = node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = node

    def delete(self, value):
        """Delete the first matching value. Return True if found."""
        if self.head is None:
            return False

        if self.head.value == value:
            self.head = self.head.next
            return True

        current = self.head
        while current.next and current.next.value != value:
            current = current.next

        if current.next is None:
            return False

        current.next = current.next.next
        return True

    def search(self, value):
        """Return the value's index, or -1 if it isn't found."""
        current = self.head
        index = 0

        while current:
            if current.value == value:
                return index
            current = current.next
            index += 1

        return -1

    def reverse(self):
        previous = None
        current = self.head

        while current:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        self.head = previous


if __name__ == "__main__":
    linked_list = LinkedList()
    linked_list.insert_end(10)
    linked_list.insert_end(20)
    linked_list.insert_beginning(5)

    print("List:", linked_list.traverse())
    print("Index of 20:", linked_list.search(20))

    linked_list.delete(10)
    print("After deleting 10:", linked_list.traverse())

    linked_list.reverse()
    print("Reversed:", linked_list.traverse())