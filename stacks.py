class ArrayStack:
    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("Cannot pop from an empty stack")
        return self.items.pop()

    def top(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


def balanced_parentheses(text):
    matching = {")": "(", "]": "[", "}": "{"}
    stack = []

    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in matching:
            if not stack or stack.pop() != matching[char]:
                return False

    return len(stack) == 0


def reverse_string_using_stack(text):
    stack = list(text)
    reversed_text = []

    while stack:
        reversed_text.append(stack.pop())

    return "".join(reversed_text)


if __name__ == "__main__":
    stack = ArrayStack()
    stack.push(10)
    stack.push(20)

    print("Top:", stack.top())
    print("Popped:", stack.pop())
    print("Balanced:", balanced_parentheses("{[()]}"))
    print("Reversed string:", reverse_string_using_stack("hello"))