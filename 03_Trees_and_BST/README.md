# 🌳 Module 03: Binary Search Trees (BST)

This module focuses on understanding non-linear hierarchical data structures using Python, specifically implementing **Binary Search Trees (BST)** and tracking node references iteratively.

---

## 📌 Features & Implementations

* **`Node` Class:** Encapsulates node data alongside left and right child references (`self.left`, `self.right`).
* **`insert(value)`:** Iteratively traverses down left/right subtrees based on value comparisons to insert new unique nodes.
* **`contains(value)`:** Performs iterative binary lookup down subtrees to check value existence in $O(\log N)$ average time complexity.

---

## ⏱️ Complexity Analysis

| Operation | Average Time | Worst Time | Space Complexity |
| :--- | :--- | :--- | :--- |
| **Insertion (`insert`)** | $O(\log N)$ | $O(N)$ | $O(1)$ |
| **Lookup (`contains`)** | $O(\log N)$ | $O(N)$ | $O(1)$ |

> **Note:** Worst-case $O(N)$ occurs when values are inserted in sequential order, turning the tree into a single line (skewed tree).

---

## 💻 How to Run

Execute the script from the root directory:
```bash
python 03_Trees_and_BST/bst.py
