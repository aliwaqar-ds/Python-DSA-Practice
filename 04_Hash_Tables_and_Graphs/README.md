# ⚡ Module 04: Hash Tables & Graphs

This module covers key-value lookup structures with **Hash Tables**, problem-solving applications, and network representations using **Undirected Graphs**.

---

## 📌 Features & Implementations

### 1. Hash Table & Sets (`hash_table.py`)
* **Custom Hash Table:** Handles collisions using **Separate Chaining** (addressing key collisions via lists).
* **Core Operations:** `set_item()`, `get_item()`, and `keys()` extraction.
* **Algorithmic Applications:**
  * Two Sum & Subarray Sum Target matching ($O(N)$ lookup).
  * Anagram Grouping & Duplicates detection.
  * Set operations for fast uniqueness & consecutive sequence tracking.

### 2. Graph (`graph.py`)
* **Adjacency List Model:** Efficient memory management space $O(|V| + |E|)$.
* **Vertex & Edge Management:** Adding/Removing vertices and handling undirected edges while cleaning up adjacent reference dependencies.

---

## ⏱️ Complexity Analysis

| Data Structure | Operation | Average Time | Space Complexity |
| :--- | :--- | :--- | :--- |
| **Hash Table** | Insertion / Lookup | $O(1)$ | $O(N)$ |
| **Graph** | Add Vertex | $O(1)$ | $O(1)$ |
| **Graph** | Add Edge | $O(1)$ | $O(1)$ |
| **Graph** | Remove Vertex | $O(|V| + |E|)$ | $O(1)$ |
