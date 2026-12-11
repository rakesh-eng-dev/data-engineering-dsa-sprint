"""
Problem: Two Sum - Pair with Given Sum
Platform: GeeksforGeeks
Difficulty: Easy
Topic: Hashing / Arrays

Problem Statement:
Given an array arr[] of integers and another integer target, determine if there
exist two distinct indices such that the sum of their elements equals target.

Time Complexity: O(N), where N is the length of arr (single pass + O(1) set lookup)
Space Complexity: O(N) in the worst case to store visited elements in a hash set
"""


class Solution:
    def twoSum(self, arr, target):
        # Step 1: Initialize an empty hash set to track numbers seen so far
        seen = set()

        # Step 2: Traverse the array once
        for num in arr:
            # Calculate the required partner value to reach target
            complement = target - num

            # Step 3: Check if the partner appeared at an earlier index
            if complement in seen:
                return True

            # Step 4: Record the current number for future elements to check against
            seen.add(num)

        # Step 5: No valid pair found after scanning the entire array
        return False


# ==========================================
# Sample Input & Output (For Local Testing)
# ==========================================
if __name__ == "__main__":
    sol = Solution()

    # Example 1 (Valid pair: -3 + 1 = -2)
    arr1, target1 = [0, -1, 2, -3, 1], -2
    print(f"Input: arr = {arr1}, target = {target1}")
    print(f"Output: {sol.twoSum(arr1, target1)}\n")  # Expected: True

    # Example 2 (No pair sums to 0)
    arr2, target2 = [1, -2, 1, 0, 5], 0
    print(f"Input: arr = {arr2}, target = {target2}")
    print(f"Output: {sol.twoSum(arr2, target2)}\n")  # Expected: False

    # Example 3 (Single element - distinct indices requirement)
    arr3, target3 = [11], 11
    print(f"Input: arr = {arr3}, target = {target3}")
    print(f"Output: {sol.twoSum(arr3, target3)}")  # Expected: False