# Python-DSA-Practice
Self-paced implementation of core Data Structures and Algorithms (DSA) and LeetCode problems in Python.
# Module 01: Linked Lists (Singly & Doubly)

This directory contains clean, hand-coded implementations of Singly Linked Lists (SLL) and Doubly Linked Lists (DLL) in Python, alongside optimal solutions to several classic algorithmic problems.

## 🛠️ Concepts Implemented

### 1. Singly Linked List (`singly_linked_list.py`)
A linear data structure where elements are stored in nodes, and each node points to the next node in the sequence.
* **Core Operations:** Append, Prepend, Pop, Pop First, Get, Set, Insert, Remove, and Reverse.
* **LeetCode Practice Patterns:**
  * **Middle of the Linked List:** Solved in a single pass using the two-pointer (fast/slow runner) technique.
  * **Loop Detection:** Implemented Floyd's cycle-finding algorithm to detect internal pointer cycles.
  * **Node Partitioning:** Grouped nodes around a value $x$ while preserving original relative order.
  * **In-Place Sub-List Reversal:** Reversed a specific range of nodes between left and right boundary indices.

### 2. Doubly Linked List (`doubly_linked_list.py`)
An extension of the linked list where each node contains a reference to both its successor and predecessor, permitting efficient bidirectional traversal.
* **Core Operations:** Dynamic pointer manipulation allowing optimized $O(1)$ deletions and insertions.
* **LeetCode Practice Patterns:**
  * **Swap First and Last Node Values:** Swapped pointer elements without destroying the chain.
  * **Bidirectional Reversal:** Inverted node connections efficiently using `prev` and `next` pointer swaps.
  * **Palindrome Checker:** Validated if a list reads the same forward and backward in $O(N)$ time.
  * **Swap Nodes in Pairs:** Swapped adjacent node pairs in-place using dummy helper pointers.

## 🚀 Complexity Summary
| Operation | Singly Linked List | Doubly Linked List |
| :--- | :--- | :--- |
| **Prepend** | $O(1)$ | $O(1)$ |
| **Append** | $O(1)$ | $O(1)$ |
| **Pop First** | $O(1)$ | $O(1)$ |
| **Pop** | $O(N)$ | $O(1)$ |
| **Lookup (by index)** | $O(N)$ | $O(N)$ (optimized to run in half the time!) |
