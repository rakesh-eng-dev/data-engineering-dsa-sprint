"""
Problem: First Repeating Element
Platform: GeeksforGeeks
Difficulty: Easy
Topic: Hashing / Arrays

Problem Statement:
Given an array arr[], find the 1-based position of the first repeating element.
The element must occur more than once, and the position of its first occurrence
from the left should be the smallest. Return -1 if no element repeats.

Time Complexity: O(N), where N is the length of arr
Space Complexity: O(N) in the worst case to store element frequencies
"""

from collections import Counter


class Solution:
    def firstRepeated(self, arr):
        # Step 1: Count total occurrences of every element in the array
        freq = Counter(arr)

        # Step 2: Scan from left to right with 1-based indexing to find
        # the earliest element that occurs more than once
        for idx, num in enumerate(arr, start=1):
            if freq[num] > 1:
                return idx

        # Step 3: Return -1 if all elements are unique
        return -1


# ==========================================
# Sample Input & Output (For Local Testing)
# ==========================================
if __name__ == "__main__":
    sol = Solution()

    # Example 1 (5 repeats and first appears at 1-based index 2, before 3 at index 3)
    arr1 = [1, 5, 3, 4, 3, 5, 6]
    print(f"Input: arr = {arr1}")
    print(f"Output: {sol.firstRepeated(arr1)}\n")  # Expected: 2

    # Example 2 (All elements appear once -> fallback to -1)
    arr2 = [1, 2, 3, 4]
    print(f"Input: arr = {arr2}")
    print(f"Output: {sol.firstRepeated(arr2)}")  # Expected: -1