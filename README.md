# 🧠 DSA & LeetCode Tracker — Striver's A2Z Sheet

![Target](https://img.shields.io/badge/Milestone-200%2B%20Problems-blue?style=for-the-badge)
![Solved](https://img.shields.io/badge/Solved-2-brightgreen?style=for-the-badge)
![Curriculum](https://img.shields.io/badge/Track-Striver%20A2Z%20Sheet-orange?style=for-the-badge)
![Profile](https://img.shields.io/badge/KLH-Y25%20B.Tech%20CSE-0e2a52?style=for-the-badge)

Personal Data Structures & Algorithms tracker maintained by **Konda Venkata Srinath** (`KL University Hyderabad — Y25 CSE`).  
Tracks verified LeetCode / Striver A2Z submissions with clean, optimal implementations, complexity analysis, and the upcoming problem queue toward the **200+ Problem Milestone** (`80 Easy + 100 Medium + 20 Hard`).

---

## 📊 Progress Overview

| Category | Target | Solved | Remaining |
| :--- | :---: | :---: | :---: |
| **Easy** | 80 | 2 | 78 |
| **Medium** | 100 | 0 | 100 |
| **Hard** | 20 | 0 | 20 |
| **Total** | **200** | **2** | **198** |

---

## ✅ Completed Questions (With Solutions & Complexity)

| # | Step / Topic | Problem | Difficulty | Pattern | Time | Space | Solution | Notes |
| :-: | :--- | :--- | :---: | :--- | :---: | :---: | :--- | :--- |
| 1 | Step 2: Sorting | [Selection Sort (Striver #1031)](https://takeuforward.org/sorting/selection-sort-algorithm/) | Easy | In-place Min Selection | `O(N^2)` | `O(1)` | [selection_sort.py](./step_02_sorting/selection_sort.py) | Accepted; selects minimum from unsorted suffix and swaps to front. |
| 2 | Step 3.1: Arrays | [LC 26 — Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | Easy | Two Pointers (Slow/Fast) | `O(N)` | `O(1)` | [lc_0026_remove_duplicates.py](./step_03_arrays/easy/lc_0026_remove_duplicates.py) | Accepted (`1 ms`, beats `71.27%`). |

---

## 🎯 Next Questions Queue (Up Next)

Full queue, pattern hints, and target complexities are tracked in **[NEXT_QUEUE.md](./NEXT_QUEUE.md)**.

### Immediate Queue (Step 3.1 — Arrays Easy)
- [ ] **[LC 283 — Move Zeroes](https://leetcode.com/problems/move-zeroes/)** *(Two Pointers swap, `O(N)` time, `O(1)` space)*
- [ ] **[LC 485 — Max Consecutive Ones](https://leetcode.com/problems/max-consecutive-ones/)** *(Single-pass streak counter, `O(N)` time, `O(1)` space)*
- [ ] **Largest & Second Largest Element in an Array** *(Single-pass max + second-max without sorting, `O(N)` time, `O(1)` space)*
- [ ] **[LC 1752 — Check if Array Is Sorted and Rotated](https://leetcode.com/problems/check-if-array-is-sorted-and-rotated/)** *(Cyclic drop count <= 1)*
- [ ] **[LC 189 — Rotate Array](https://leetcode.com/problems/rotate-array/)** *(Reversal algorithm in-place, `O(N)` time, `O(1)` space)*
- [ ] **[LC 268 — Missing Number](https://leetcode.com/problems/missing-number/)** *(XOR or Gauss sum `N*(N+1)/2`)*
- [ ] **[LC 136 — Single Number](https://leetcode.com/problems/single-number/)** *(Bitwise XOR cancellation)*

### Sorting Basics Backlog (Step 2)
- [ ] **Bubble Sort** *(Adjacent swap + early-exit flag)*
- [ ] **Insertion Sort** *(Shift element left into sorted prefix)*

---

## 📁 Repository Structure

```text
dsa-striver-a2z-tracker/
├── README.md                                  # Master dashboard & progress tracker
├── NEXT_QUEUE.md                              # Upcoming problems, hints & milestone roadmap
├── step_02_sorting/
│   └── selection_sort.py                      # Striver #1031
└── step_03_arrays/
    └── easy/
        └── lc_0026_remove_duplicates.py       # LeetCode 26 (Two Pointers)
```
