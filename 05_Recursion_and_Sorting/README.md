# 🏁 Module 05: Recursion, Tree Traversals & Sorting Algorithms

This module marks the finale of my DSA series, covering advanced recursive problem solving, Tree Traversals (BFS & DFS), and foundational/advanced Sorting Algorithms.

---

## 📌 Features & Implementations

### 1. Advanced Recursive Binary Search Trees (`recursive_bst_and_traversals.py`)
* **Recursive Operations:** `r_contains()`, `r_insert()`, and complex `delete_node()` logic handling sub-tree minimums.
* **Tree Traversals:**
  * **Breadth-First Search (BFS):** Level-order traversal using an auxiliary Queue.
  * **Depth-First Search (DFS):** Pre-Order, In-Order, and Post-Order traversals[cite: 15].
* **LeetCode Patterns:**
  * Validating BST integrity (`is_valid_bst`) using In-Order traversal[cite: 15].
  * Finding the $k$-th smallest element iteratively and recursively[cite: 15].

### 2. Basic Sorting Algorithms (`basic_sorts.py`)
* **Bubble Sort:** In-place element swapping ($O(N^2)$).
* **Selection Sort:** Minimum value tracking ($O(N^2)$)[cite: 12].
* **Insertion Sort:** Ideal for partially sorted data ($O(N^2)$)[cite: 12].

### 3. Divide & Conquer Sorting (`merge_sort.py` & `quick_sort.py`)
* **Merge Sort:** Recursive array splitting and merging ($O(N \log N)$)[cite: 13].
* **Quick Sort:** In-place partitioning around a pivot point ($O(N \log N)$ average)[cite: 14].

---

## ⏱️ Complexity Summary

| Algorithm / Operation | Time Complexity (Avg) | Space Complexity |
| :--- | :--- | :--- |
| **Bubble / Selection / Insertion Sort** | $O(N^2)$ | $O(1)$[cite: 12] |
| **Merge Sort** | $O(N \log N)$ | $O(N)$[cite: 13] |
| **Quick Sort** | $O(N \log N)$ | $O(\log N)$[cite: 14] |
| **BFS / DFS Traversals** | $O(N)$ | $O(N)$[cite: 15] |
