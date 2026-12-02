# ⏭️ Next Questions Queue (Striver A2Z Roadmap)

Prioritized queue of upcoming problems so every daily 15–40 minute DSA rep starts with zero friction.

---

## 🔥 Priority Batch 1 — Immediate Next (Step 3.1: Arrays Easy)

| Order | Problem | Link | Core Pattern | Target Complexity | Status |
| :---: | :--- | :--- | :--- | :---: | :---: |
| 1 | **LC 283 — Move Zeroes** | [LeetCode 283](https://leetcode.com/problems/move-zeroes/) | Two Pointers (writer `left` + reader `right` swap) | `O(N)` / `O(1)` | `[ ]` Pending Submission |
| 2 | **LC 485 — Max Consecutive Ones** | [LeetCode 485](https://leetcode.com/problems/max-consecutive-ones/) | Single-pass running streak + reset on `0` | `O(N)` / `O(1)` | `[ ]` Pending Submission |
| 3 | **Second Largest Element (No Sorting)** | [Striver A2Z 3.1](https://takeuforward.org/data-structure/find-second-smallest-and-second-largest-element-in-an-array/) | Track `largest` & `second_largest` in one pass | `O(N)` / `O(1)` | `[ ]` Queued |
| 4 | **LC 1752 — Check if Array Is Sorted and Rotated** | [LeetCode 1752](https://leetcode.com/problems/check-if-array-is-sorted-and-rotated/) | Count circular drops `nums[i] > nums[(i+1)%n]` | `O(N)` / `O(1)` | `[ ]` Queued |
| 5 | **LC 189 — Rotate Array by K** | [LeetCode 189](https://leetcode.com/problems/rotate-array/) | Reverse whole, reverse `[0:k]`, reverse `[k:n]` | `O(N)` / `O(1)` | `[ ]` Queued |
| 6 | **LC 268 — Missing Number** | [LeetCode 268](https://leetcode.com/problems/missing-number/) | Bitwise XOR or `N*(N+1)//2 - sum(nums)` | `O(N)` / `O(1)` | `[ ]` Queued |
| 7 | **LC 136 — Single Number** | [LeetCode 136](https://leetcode.com/problems/single-number/) | XOR accumulator (`a ^ a = 0`) | `O(N)` / `O(1)` | `[ ]` Queued |

---

## 🧱 Priority Batch 2 — Step 2 Sorting Completion

| Order | Problem | Core Pattern | Target Complexity | Status |
| :---: | :--- | :--- | :---: | :---: |
| 1 | **Bubble Sort** | Repeated adjacent swaps; break early if `swapped == False` | `O(N^2)` avg, `O(N)` best | `[ ]` Queued |
| 2 | **Insertion Sort** | Insert `arr[i]` into sorted prefix `[0..i-1]` | `O(N^2)` avg, `O(N)` best | `[ ]` Queued |
| 3 | **Merge Sort** | Divide & conquer + two-way merge | `O(N log N)` / `O(N)` | `[ ]` Queued |
| 4 | **Quick Sort** | Lomuto / Hoare partition around pivot | `O(N log N)` avg / `O(log N)` | `[ ]` Queued |

---

## 🚀 Priority Batch 3 — First Array Mediums (Step 3.2)

- [ ] **[LC 1 — Two Sum](https://leetcode.com/problems/two-sum/)** *(Hash map value -> index, `O(N)`)*
- [ ] **[LC 75 — Sort Colors](https://leetcode.com/problems/sort-colors/)** *(Dutch National Flag 3-pointer, `O(N)` / `O(1)`)*
- [ ] **[LC 169 — Majority Element](https://leetcode.com/problems/majority-element/)** *(Boyer-Moore Voting Algorithm, `O(N)` / `O(1)`)*
- [ ] **[LC 53 — Maximum Subarray](https://leetcode.com/problems/maximum-subarray/)** *(Kadane's Algorithm, `O(N)` / `O(1)`)*
- [ ] **[LC 121 — Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)** *(Track running `min_price` + `max_profit`)*
