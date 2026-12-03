# ⏭️ Next Questions Queue (Striver A2Z Roadmap)

Prioritized queue of upcoming problems so every daily 15–40 minute DSA rep starts with zero friction.

---

## 🔥 Priority Batch 1 — Immediate Next (Step 3.2: Array Mediums)

| Order | Problem | Link | Core Pattern | Target Complexity | Status |
| :---: | :--- | :--- | :--- | :---: | :---: |
| 1 | **LC 53 — Maximum Subarray** | [LeetCode 53](https://leetcode.com/problems/maximum-subarray/) | Kadane's Algorithm (`curr_sum`, `best_sum`) | `O(N)` / `O(1)` | `[ ]` Up Next |
| 2 | **LC 2149 — Rearrange Array Elements by Sign** | [LeetCode 2149](https://leetcode.com/problems/rearrange-array-elements-by-sign/) | Even/odd placement pointers | `O(N)` / `O(N)` | `[ ]` Up Next |
| 3 | **LC 31 — Next Permutation** | [LeetCode 31](https://leetcode.com/problems/next-permutation/) | Find pivot, swap next greater, reverse suffix | `O(N)` / `O(1)` | `[ ]` Queued |
| 4 | **LC 128 — Longest Consecutive Sequence** | [LeetCode 128](https://leetcode.com/problems/longest-consecutive-sequence/) | Hash set streak starts where `x - 1 not in s` | `O(N)` / `O(N)` | `[ ]` Queued |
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

## 🚀 Priority Batch 3 — Next Step (Step 3.2 & 3.3 Matrix / Subarrays)

- [ ] **[LC 560 — Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/)** *(Prefix sum + frequency hash map, `O(N)` / `O(N)`)*
- [ ] **[LC 73 — Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/)** *(First row/col marker flags, `O(M*N)` / `O(1)`)*
- [ ] **[LC 48 — Rotate Image](https://leetcode.com/problems/rotate-image/)** *(Transpose + reverse each row, `O(N^2)` / `O(1)`)*
- [ ] **[LC 54 — Spiral Matrix](https://leetcode.com/problems/spiral-matrix/)** *(4-boundary traversal `top, bottom, left, right`)*
