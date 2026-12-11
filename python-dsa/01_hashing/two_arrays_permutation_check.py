"""
Problem: Two Arrays Permutation Check (Check if two arrays are equal or not)
Platform: GeeksforGeeks
Difficulty: Easy
Topic: Hashing

Problem Statement:
Given two arrays a[] and b[] of equal size, determine whether the given arrays
are permutations of each other (contain the exact same elements with identical
frequencies, regardless of order).

Time Complexity: O(N), where N is the length of the arrays
Space Complexity: O(N) in the worst case for storing element frequencies
"""


class Solution:
    def checkPermutation(self, a: list[int], b: list[int]) -> bool:
        # Step 1: Arrays of different lengths cannot be permutations
        if len(a) != len(b):
            return False

        # Step 2: Count frequency of every element in array 'a'
        freq = {}
        for num in a:
            freq[num] = freq.get(num, 0) + 1

        # Step 3: Decrement frequencies using elements from array 'b'
        for num in b:
            # If element doesn't exist in 'a' or appears more times in 'b', fail early
            if freq.get(num, 0) == 0:
                return False
            freq[num] -= 1

        # Step 4: Equal lengths + no excess elements in 'b' guarantees an exact match
        return True


# ==========================================
# Sample Input & Output (For Local Testing)
# ==========================================
if __name__ == "__main__":
    sol = Solution()

    # Example 1 (Valid permutation)
    a1, b1 = [1, 2, 5, 4, 0], [2, 4, 5, 0, 1]
    print(f"Input: a = {a1}, b = {b1}")
    print(f"Output: {sol.checkPermutation(a1, b1)}\n")  # Expected: True

    # Example 2 (Different elements)
    a2, b2 = [1, 2, 5], [2, 4, 15]
    print(f"Input: a = {a2}, b = {b2}")
    print(f"Output: {sol.checkPermutation(a2, b2)}\n")  # Expected: False

    # Edge Case (Duplicate elements with different counts)
    a3, b3 = [1, 2, 2], [1, 1, 2]
    print(f"Input: a = {a3}, b = {b3}")
    print(f"Output: {sol.checkPermutation(a3, b3)}")  # Expected: False