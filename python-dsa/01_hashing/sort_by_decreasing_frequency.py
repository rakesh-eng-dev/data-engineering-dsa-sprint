"""
Problem: Sort by Decreasing Frequency
Platform: GeeksforGeeks
Difficulty: Medium
Topic: Hashing / Sorting

Problem Statement:
Given an array of integers arr[], sort the array according to the frequency of
elements such that elements with higher frequency come first. If two elements
have the same frequency, the smaller number comes first.

Time Complexity: O(N log N), where N is the length of arr (due to sorting)
Space Complexity: O(N) to store frequencies and the sorted output array
"""

from collections import Counter


class Solution:
    def sortByFreq(self, arr: list[int]) -> list[int]:
        # Step 1: Count the frequency of every element in O(N) time
        freq = Counter(arr)

        # Step 2: Sort using a tuple key (-frequency, value)
        # - Negative frequency sorts higher frequencies first (descending)
        # - Positive value breaks ties by placing smaller numbers first (ascending)
        return sorted(arr, key=lambda x: (-freq[x], x))


# ==========================================
# Sample Input & Output (For Local Testing)
# ==========================================
if __name__ == "__main__":
    sol = Solution()

    # Example 1 (Tie between 4 and 5 -> smaller number 4 comes first)
    arr1 = [5, 5, 4, 6, 4]
    print(f"Input: arr = {arr1}")
    print(f"Output: {sol.sortByFreq(arr1)}\n")  # Expected: [4, 4, 5, 5, 6]

    # Example 2 (9 has frequency 3; tie between 2 and 5 -> 2 comes first)
    arr2 = [9, 9, 9, 2, 5]
    print(f"Input: arr = {arr2}")
    print(f"Output: {sol.sortByFreq(arr2)}")  # Expected: [9, 9, 9, 2, 5]