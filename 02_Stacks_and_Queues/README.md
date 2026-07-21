# Module 02: Stacks & Queues

This directory contains clean Python implementations of Stacks (LIFO) and Queues (FIFO) using both Linked Node structures and standard Dynamic Arrays, as well as solutions to classic algorithmic patterns.

## 🛠️ Concepts Implemented

### 1. Node-Based Stack & Queue (`stack_and_queue_linked_list.py`)
* **Stack (LIFO):** Implemented using single pointers where `push` and `pop` operate at the top ($O(1)$ time complexity).
* **Queue (FIFO):** Implemented using `first` and `last` pointers where `enqueue` appends to the tail and `dequeue` removes from the head ($O(1)$ time complexity).

### 2. Algorithmic Challenges (`stack_and_queue_challenges.py`)
* **Balanced Parentheses:** Validates balanced bracket sequences using a stack in $O(N)$ time.
* **String Reversal:** Inverts string characters using LIFO operations.
* **Sort Stack:** Sorts a stack in-place using an auxiliary stack ($O(N^2)$ time complexity).
* **Queue via Two Stacks (`MyQueue`):** Simulates a FIFO Queue structure using two LIFO Stacks with amortized $O(1)$ operations.

## 🚀 Complexity Summary
| Data Structure / Operation | Push / Enqueue | Pop / Dequeue | Peek / Top | Space Complexity |
| :--- | :--- | :--- | :--- | :--- |
| **Stack (LinkedList/Array)** | $O(1)$ | $O(1)$ | $O(1)$ | $O(N)$ |
| **Queue (LinkedList)** | $O(1)$ | $O(1)$ | $O(1)$ | $O(N)$ |
| **Queue via 2 Stacks (`MyQueue`)** | $O(1)$ amortized | $O(1)$ amortized | $O(1)$ | $O(N)$ |
