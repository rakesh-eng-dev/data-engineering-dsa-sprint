"""
Problem: Non-Repeating Element
Platform: GeeksforGeeks
Difficulty: Easy
Topic: Hashing / Arrays

Problem Statement:
Find the first non-repeating element in a given array arr[] of non-zero
integers. If no non-repeating element exists, return 0.

Time Complexity: O(N), where N is the length of arr
Space Complexity: O(N) in the worst case to store element frequencies
"""

from collections import Counter


class Solution:
    def firstNonRepeating(self, arr):
        # Step 1: Count occurrences of every element in the array
        freq = Counter(arr)

        # Step 2: Traverse the original array in order to find the first unique element
        for num in arr:
            if freq[num] == 1:
                return num

        # Step 3: Return 0 if all elements repeat
        return 0


# ==========================================
# Sample Input & Output (For Local Testing)
# ==========================================
if __name__ == "__main__":
    sol = Solution()

    # Example 1 (3 is the first element with frequency 1)
    arr1 = [-1, 2, -1, 3, 2]
    print(f"Input: arr = {arr1}")
    print(f"Output: {sol.firstNonRepeating(arr1)}\n")  # Expected: 3

    # Example 2 (All elements repeat -> fallback to 0)
    arr2 = [1, 1, 1]
    print(f"Input: arr = {arr2}")
    print(f"Output: {sol.firstNonRepeating(arr2)}")  # Expected: 0