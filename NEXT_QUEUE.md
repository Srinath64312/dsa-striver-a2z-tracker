# ⏭️ Next Questions Queue (Striver A2Z Roadmap)

Prioritized queue of upcoming problems so every daily 15–40 minute DSA rep starts with zero friction.

---

## 🔥 Priority Batch 1 — Immediate Next (Step 3.2 & 3.3: Matrix & Arrays)

| Order | Problem | Link | Core Pattern | Target Complexity | Status |
| :---: | :--- | :--- | :--- | :---: | :---: |
| 1 | **LC 54 — Spiral Matrix** | [LeetCode 54](https://leetcode.com/problems/spiral-matrix/) | 4-boundary traversal (`top, bottom, left, right`) | `O(M*N)` / `O(1)` | `[ ]` Up Next |
| 2 | **LC 118 — Pascal's Triangle** | [LeetCode 118](https://leetcode.com/problems/pascals-triangle/) | Row-by-row DP | `O(N^2)` / `O(N^2)` | `[ ]` Up Next |
| 3 | **LC 229 — Majority Element II** | [LeetCode 229](https://leetcode.com/problems/majority-element-ii/) | Extended Boyer-Moore (`> n/3`, 2 candidates) | `O(N)` / `O(1)` | `[ ]` Queued |
| 4 | **LC 15 — 3Sum** | [LeetCode 15](https://leetcode.com/problems/3sum/) | Sort + Two Pointers + skip duplicates | `O(N^2)` / `O(1)` | `[ ]` Queued |
| 5 | **Second Largest Element (No Sorting)** | [Striver A2Z 3.1](https://takeuforward.org/data-structure/find-second-smallest-and-second-largest-element-in-an-array/) | Track `largest` & `second_largest` in one pass | `O(N)` / `O(1)` | `[ ]` Queued |

---

## 🧱 Priority Batch 2 — Step 2 Sorting Completion

| Order | Problem | Core Pattern | Target Complexity | Status |
| :---: | :--- | :--- | :---: | :---: |
| 1 | **Bubble Sort** | Repeated adjacent swaps; break early if `swapped == False` | `O(N^2)` avg, `O(N)` best | `[ ]` Queued |
| 2 | **Insertion Sort** | Insert `arr[i]` into sorted prefix `[0..i-1]` | `O(N^2)` avg, `O(N)` best | `[ ]` Queued |
| 3 | **Merge Sort** | Divide & conquer + two-way merge | `O(N log N)` / `O(N)` | `[ ]` Queued |
| 4 | **Quick Sort** | Lomuto / Hoare partition around pivot | `O(N log N)` avg / `O(log N)` | `[ ]` Queued |

---

## 🚀 Priority Batch 3 — Step 3.3 Hard Prep & Binary Search Intro

- [ ] **[LC 56 — Merge Intervals](https://leetcode.com/problems/merge-intervals/)** *(Sort by start time + merge overlapping intervals)*
- [ ] **[LC 88 — Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/)** *(Fill from back with 3 pointers, `O(M+N)` / `O(1)`)*
- [ ] **[LC 152 — Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/)** *(Track both `max_prod` and `min_prod` for negatives)*
- [ ] **[LC 704 — Binary Search](https://leetcode.com/problems/binary-search/)** *(Step 4.1 Binary Search kickoff)*
