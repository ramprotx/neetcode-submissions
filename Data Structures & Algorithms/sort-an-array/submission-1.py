class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def merge(arr, L, M, R):
            # Copy left half arr[L..M] into its own list (inclusive of M)
            left = arr[L:M+1]
            # Copy right half arr[M+1..R] into its own list (inclusive of R)
            right = arr[M+1:R+1]
            # i = write pointer into arr (starts at L); j, k = read pointers into left, right
            i, j, k = L, 0, 0

            # While BOTH halves still have elements to compare
            while j < len(left) and k < len(right):
                # '<=‘ keeps merge sort stable (left wins ties)
                if left[j] <= right[k]:
                    arr[i] = left[j]   # take smaller element from left
                    j += 1             # advance left read pointer
                else:
                    arr[i] = right[k]  # take smaller element from right
                    k += 1             # advance right read pointer
                i += 1                 # advance write pointer

            # Right half exhausted — copy remaining left elements
            while j < len(left):
                arr[i] = left[j]
                j += 1
                i += 1

            # Left half exhausted — copy remaining right elements
            while k < len(right):
                arr[i] = right[k]
                k += 1
                i += 1

        def mergeSort(arr, l, r):
            # Base case: range of size 0 or 1 is already sorted
            if l >= r:
                return
            # Midpoint (floor). e.g. (0+4)//2 = 2
            m = (l + r) // 2
            # Recursively sort the left half [l..m]
            mergeSort(arr, l, m)
            # Recursively sort the right half [m+1..r]
            mergeSort(arr, m + 1, r)
            # Merge the two sorted halves back into arr[l..r]
            merge(arr, l, m, r)

        # Sort the whole array (inclusive right bound)
        mergeSort(nums, 0, len(nums) - 1)
        return nums
        
# class Solution:
#     def sortArray(self, nums: List[int]) -> List[int]:
#         # Sort nums in place using heap sort (O(n log n) time, O(1) extra space)
#         # Example: nums = [5, 10, 2, 1, 3]  ->  output [1, 2, 3, 5, 10]
#         self.heapSort(nums)
#         # Return the now-sorted array (mutated in place)
#         return nums

#     def heapify(self, arr, n, i):
#         # Left child index = 2*i + 1  (i << 1 is a bitshift equivalent to i * 2)
#         l = (i << 1) + 1
#         # Right child index = 2*i + 2
#         r = (i << 1) + 2
#         # Assume the current node is the largest among {i, l, r}
#         largestNode = i

#         # Bounds check + if left child is bigger, mark it as largest
#         # (n shrinks during extraction phase, so bounds check is essential)
#         if l < n and arr[l] > arr[largestNode]:
#             largestNode = l

#         # Bounds check + if right child is bigger, mark it as largest
#         if r < n and arr[r] > arr[largestNode]:
#             largestNode = r

#         # If a child was larger, swap it up so parent >= children (max-heap)
#         if largestNode != i:
#             arr[i], arr[largestNode] = arr[largestNode], arr[i]
#             # The swap may break the heap property in that subtree, so recurse on it
#             self.heapify(arr, n, largestNode)

#     def heapSort(self, arr):
#         n = len(arr)
#         # n = 5  for [5, 10, 2, 1, 3]

#         # Phase 1: Build a max-heap bottom-up.
#         # Nodes from index n//2 onward are leaves (already valid heaps of size 1),
#         # so we only heapify internal nodes, going from last internal node up to root.
#         # Range here: i = 1, then i = 0.
#         for i in range(n // 2 - 1, -1, -1):
#             self.heapify(arr, n, i)
#         # After i=1: node 1 has children 3,4 -> [5, 10, 2, 1, 3] (10 already > 1,3)
#         # After i=0: node 0 has children 1,2 -> swap 5 and 10 -> [10, 5, 2, 1, 3]
#         #   recurse at idx 1: children 3,4 (values 1,3) -> swap 5 and 3 -> [10, 3, 2, 1, 5]
#         # Max-heap ready: [10, 3, 2, 1, 5]

#         # Phase 2: Extract max repeatedly.
#         # Each iteration moves the current max (root) to position i (its final sorted spot),
#         # then re-heapifies the shrinking region [0..i).
#         # Loop runs i = 4, 3, 2, 1
#         for i in range(n - 1, 0, -1):
#             # Swap root (current max) with the last element of the heap region
#             arr[0], arr[i] = arr[i], arr[0]
#             # Restore heap property on the reduced heap [0..i)
#             self.heapify(arr, i, 0)

#         # Trace of phase 2:
#         #   start:            [10, 3, 2, 1, 5]
#         #   i=4: swap 10<->5  -> [5, 3, 2, 1 | 10]  heapify [0..4) -> [5, 3, 2, 1 | 10]
#         #   i=3: swap 5<->1   -> [1, 3, 2 | 5, 10]  heapify [0..3) -> [3, 1, 2 | 5, 10]
#         #   i=2: swap 3<->2   -> [2, 1 | 3, 5, 10]  heapify [0..2) -> [2, 1 | 3, 5, 10]
#         #   i=1: swap 2<->1   -> [1 | 2, 3, 5, 10]  heapify [0..1) -> [1 | 2, 3, 5, 10]
#         #   final: [1, 2, 3, 5, 10]  ✓