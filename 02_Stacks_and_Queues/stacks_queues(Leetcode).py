class Stack:
    def __init__(self):
        self.stack_list = []

    def print_stack(self):
        for i in range(len(self.stack_list) -1,-1,-1):
            print(self.stack_list[i])

    def is_empty(self):
        return len(self.stack_list) == 0
    
    def peek(self):
        if self.is_empty():
            return None
        return self.stack_list[-1]
    
    def push(self,value):
        self.stack_list.append(value)

    def pop(self):
        if self.is_empty():
            return None
        return self.stack_list.pop()
    

def is_balanced_parentheses(parentheses):
    stack = Stack()
    for p in parentheses:
        if p == '(':
            stack.push(p)
        elif p == ')':
            if stack.is_empty() or stack.pop() != '(':
                return False
    return stack.is_empty()

def reverse_string(string):
    stack = Stack()
    reversed_string = ""
    for char in string:
        stack.push(char)
    while not stack.is_empty():
        reversed_string += stack.pop()
    return string

def sort_stack(stack):
    additional_stack = Stack()
    while not stack.is_empty():
        temp = stack.pop()
        while not additional_stack.is_empty() and additional_stack.peek() > temp:
            stack.push(additional_stack.pop())
        additional_stack.push(temp)
    while not additional_stack.is_empty():
        stack.push(additional_stack.pop())
    return stack

class MyQueue:
    def __init__(self):
        self.stack1 = []
        self.stack2 = []
    
    def is_empty(self):
        return len(self.stack1) == 0
    
    def peek(self):
        return self.stack1[-1]

    def enqueue(self,value):
        while len(self.stack1) > 0:
            self.stack2.append(self.stack1.pop())
        self.stack1.append(value)
        while len(self.stack2) > 0:
            self.stack1.append(self.stack2.pop())

    def dequeue(self):
        if self.is_empty():
            return None
        return self.stack1.pop()
    

    



    
    
        

























q = MyQueue()

# Enqueue some values
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)

# Output the front of the queue
# print("Front of the queue:", q.peek())

# # Check if the queue is empty
# print("Is the queue empty?", q.is_empty())
# Output the front of the queue
print("Front of the queue:", q.peek())

# Dequeue some values
print("Dequeued value:", q.dequeue())
print("Dequeued value:", q.dequeue())

# Enqueue another value
q.enqueue(4)

# Output the front of the queue again
print("Front of the queue:", q.peek())

# Dequeue all remaining values
print("Dequeued value:", q.dequeue())
print("Dequeued value:", q.dequeue())

# Check if the queue is empty
print("Is the queue empty?", q.is_empty())

# Dequeue from an empty queue and check if it returns None
print("Dequeued value from empty queue:", q.dequeue())




# my_stack = Stack()
# my_stack.push(1)
# my_stack.push(2)
# my_stack.push(3)
# my_stack.print_stack()    
# my_stack = Stack()
# my_stack.push(1)
# my_stack.push(2)
# my_stack.push(3)

# print("Stack before pop():")
# my_stack.print_stack()

# print("\nPopped node:")
# print(my_stack.pop())

# print("\nStack after pop():")
# my_stack.print_stack()
# my_stack = Stack()
# my_stack.push(3)
# my_stack.push(1)
# my_stack.push(5)
# my_stack.push(4)
# my_stack.push(2)

# print("Stack before sort_stack():")
# my_stack.print_stack()

# sort_stack(my_stack)

# print("\nStack after sort_stack:")
# my_stack.print_stack()
