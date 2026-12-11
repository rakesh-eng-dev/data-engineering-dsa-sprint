"""
Problem: Count Non-Repeated Elements
Platform: GeeksforGeeks
Difficulty: Easy
Topic: Hashing

Problem Statement:
Given an array of integers arr[], return the count of non-repeated elements
(elements that appear with a frequency of exactly 1) in the array.

Time Complexity: O(N), where N is the length of arr
Space Complexity: O(N) in the worst case when all elements are unique
"""


class Solution:
    def countNonRepeated(self, arr):
        # Step 1: Build a frequency map for every element in arr
        freq = {}
        for num in arr:
            freq[num] = freq.get(num, 0) + 1

        # Step 2: Count how many elements appeared exactly once
        total = 0
        for count in freq.values():
            if count == 1:
                total += 1

        return total


# ==========================================
# Sample Input & Output (For Local Testing)
# ==========================================
if __name__ == "__main__":
    sol = Solution()

    # Example 1 (4, 5, 6, 7 appear once)
    arr1 = [1, 1, 2, 2, 3, 3, 4, 5, 6, 7]
    print(f"Input: arr = {arr1}")
    print(f"Output: {sol.countNonRepeated(arr1)}\n")  # Expected: 4

    # Example 2 (20, 30, 40 appear once)
    arr2 = [10, 20, 30, 40, 10]
    print(f"Input: arr = {arr2}")
    print(f"Output: {sol.countNonRepeated(arr2)}")  # Expected: 3