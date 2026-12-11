"""
Problem: Separate Chaining in Hashing
Platform: GeeksforGeeks
Difficulty: Easy
Topic: Hashing

Problem Statement:
Given an integer m representing the size of a hash table and an array arr[]
of distinct integers, insert all elements of the array into the hash table
using the Separate Chaining technique. Return a 2D array where each inner
list holds the elements mapped to that slot in insertion order.

Time Complexity: O(N + m), where N is the length of arr and m is the hash table size
Space Complexity: O(N + m) to store the 2D hash table structure
"""


class Solution:
    def separateChaining(self, arr, m):
        # Step 1: Initialize a 2D list with m independent empty buckets
        # (Avoid [[]] * m as it creates shared references to the same inner list)
        hash_table = [[] for _ in range(m)]

        # Step 2: Map each element to its bucket index and append it
        for num in arr:
            idx = num % m
            hash_table[idx].append(num)

        # Step 3: Return the populated 2D hash table
        return hash_table


# ==========================================
# Sample Input & Output (For Local Testing)
# ==========================================
if __name__ == "__main__":
    sol = Solution()

    # Example 1
    arr1, m1 = [6, 4, 10, 13, 5], 4
    print(f"Input: arr = {arr1}, m = {m1}")
    print(f"Output: {sol.separateChaining(arr1, m1)}\n")
    # Expected: [[4], [13, 5], [6, 10], []]

    # Example 2
    arr2, m2 = [12, 45, 36, 86, 10], 3
    print(f"Input: arr = {arr2}, m = {m2}")
    print(f"Output: {sol.separateChaining(arr2, m2)}")
    # Expected: [[12, 45, 36], [10], [86]]