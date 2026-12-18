class ArrayQueue:
    """FIFO queue implemented using a Python list."""

    def __init__(self):
        self.items = []

    def enqueue(self, value):
        self.items.append(value)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Cannot dequeue from an empty queue")
        return self.items.pop(0)

    def front(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.items[0]

    def rear(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


class CircularQueue:
    """Fixed-capacity FIFO queue. Enqueue returns False when the queue is full."""

    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("Capacity must be positive")

        self.data = [None] * capacity
        self.capacity = capacity
        self.front_index = 0
        self.size = 0

    def enqueue(self, value):
        if self.is_full():
            return False

        rear_index = (self.front_index + self.size) % self.capacity
        self.data[rear_index] = value
        self.size += 1
        return True

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Cannot dequeue from an empty queue")

        value = self.data[self.front_index]
        self.data[self.front_index] = None
        self.front_index = (self.front_index + 1) % self.capacity
        self.size -= 1
        return value

    def front(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.data[self.front_index]

    def rear(self):
        if self.is_empty():
            raise IndexError("Queue is empty")

        rear_index = (self.front_index + self.size - 1) % self.capacity
        return self.data[rear_index]

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size == self.capacity


if __name__ == "__main__":
    queue = ArrayQueue()
    queue.enqueue(10)
    queue.enqueue(20)
    print("Front and rear:", queue.front(), queue.rear())
    print("Dequeued:", queue.dequeue())

    circular_queue = CircularQueue(3)
    circular_queue.enqueue(1)
    circular_queue.enqueue(2)
    circular_queue.enqueue(3)
    print("Circular queue full:", circular_queue.is_full())
    print("Dequeued:", circular_queue.dequeue())