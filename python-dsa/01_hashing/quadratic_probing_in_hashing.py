"""
Problem: Quadratic Probing in Hashing
Platform: GeeksforGeeks
Difficulty: Easy
Topic: Hashing

Problem Statement:
Given an array arr[] of integers and an integer m representing the size of a
hash table, insert each element of the array into the hash table using
Quadratic Probing for collision resolution:
    newIndex = (h + i^2) % m, where h = key % m and i = 1, 2, 3, ...
Return the resulting hash table, where each unoccupied slot contains -1.

Time Complexity: O(N * m) in the worst case
Space Complexity: O(m) for the hash table
"""


class Solution:
    def quadraticProbing(self, arr, m):
        # Step 1: Initialize hash table of size m with -1 (denoting empty slots)
        hash_table = [-1] * m

        # Step 2: Insert each element from arr into the hash table
        for num in arr:
            # Keep the base hash index 'h' fixed for all probes of this element
            h = num % m

            # Step 3: Probe using (h + i^2) % m for i = 0, 1, 2, ..., m - 1
            for i in range(m):
                idx = (h + i * i) % m

                # Case 1: Empty slot found -> insert element and stop probing
                if hash_table[idx] == -1:
                    hash_table[idx] = num
                    break

                # Case 2: Duplicate element already present -> ignore and stop probing
                if hash_table[idx] == num:
                    break

        return hash_table


# ==========================================
# Sample Input & Output (For Local Testing)
# ==========================================
if __name__ == "__main__":
    sol = Solution()

    # Example 1
    arr1, m1 = [21, 10, 33, 43], 5
    print(f"Input: arr = {arr1}, m = {m1}")
    print(f"Output: {sol.quadraticProbing(arr1, m1)}\n")
    # Expected: [10, 21, -1, 33, 43]

    # Example 2
    arr2, m2 = [31, 48, 37, 70], 4
    print(f"Input: arr = {arr2}, m = {m2}")
    print(f"Output: {sol.quadraticProbing(arr2, m2)}")
    # Expected: [48, 37, 70, 31]