"""
Problem: Linear Probing in Hashing
Platform: GeeksforGeeks
Difficulty: Easy
Topic: Hashing

Problem Statement:
Given an array arr[] of integers and a hash table of size m, insert the elements
of the array into the hash table using linear probing to handle collisions.
- Colliding elements must be mapped to the position [(value + 1) % m].
- Duplicate elements should not be inserted again.
- If there is no space left to insert a new element, simply discard that element.

Time Complexity: O(N * m) in the worst case (when many collisions occur)
Space Complexity: O(m) for the hash table
"""


class Solution:
    def linearProbing(self, arr, m):
        # Step 1: Initialize the hash table of size m with -1 (empty slots)
        hash_table = [-1] * m

        # Step 2: Iterate through each element in the input array
        for num in arr:
            # Compute the initial hash index
            idx = num % m

            # Step 3: Probe at most m times to avoid infinite loops if table is full
            for _ in range(m):
                # Case 1: Empty slot found -> insert element and stop probing
                if hash_table[idx] == -1:
                    hash_table[idx] = num
                    break

                # Case 2: Duplicate key already exists -> ignore and stop probing
                if hash_table[idx] == num:
                    break

                # Case 3: Collision with a different value -> move to next slot circularly
                idx = (idx + 1) % m

        return hash_table


# ==========================================
# Sample Input & Output (For Local Testing)
# ==========================================
if __name__ == "__main__":
    sol = Solution()

    # Example 1
    arr1, m1 = [3, 11, 10], 3
    print(f"Input: arr = {arr1}, m = {m1}")
    print(f"Output: {sol.linearProbing(arr1, m1)}\n")  # Expected: [3, 10, 11]

    # Example 2 (Collision handling)
    arr2, m2 = [4, 14, 24, 44], 10
    print(f"Input: arr = {arr2}, m = {m2}")
    print(f"Output: {sol.linearProbing(arr2, m2)}\n")  # Expected: [-1, -1, -1, -1, 4, 14, 24, 44, -1, -1]

    # Example 3 (Duplicate elements)
    arr3, m3 = [5, 5, 5, 5, 5], 5
    print(f"Input: arr = {arr3}, m = {m3}")
    print(f"Output: {sol.linearProbing(arr3, m3)}")  # Expected: [5, -1, -1, -1, -1]