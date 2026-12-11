"""
Problem: Sort According to Another Array (Relative Sort Array)
Platform: GeeksforGeeks
Difficulty: Medium
Topic: Hashing / Sorting

Problem Statement:
Given two integer arrays a1[] and a2[], sort a1[] in-place such that the relative
positions of elements in a1[] match their order in a2[]. If elements repeat
in a2[], consider only their first occurrence. Elements not present in a2[]
must appear at the end of a1[] in ascending order.

Time Complexity: O(N log N + M), where N = len(a1) and M = len(a2)
Space Complexity: O(M) for the rank lookup dictionary (in-place sort on a1)
"""


class Solution:
    def relativeSort(self, a1, a2):
        # Step 1: Record the first-occurrence index of each element in a2
        rank = {}
        for idx, num in enumerate(a2):
            if num not in rank:
                rank[num] = idx

        # Step 2: Sort a1 IN-PLACE so the GfG driver sees the updated list
        # - Elements in a2 get ranked by their index (0, 1, 2, ...)
        # - Elements missing from a2 get float("inf") so they move to the end
        # - Ties break by ascending element value 'x'
        a1.sort(key=lambda x: (rank.get(x, float("inf")), x))

        # Step 3: Return a1 as well for compatibility
        return a1


# ==========================================
# Sample Input & Output (For Local Testing)
# ==========================================
if __name__ == "__main__":
    sol = Solution()

    # Example 1 (Duplicate '2' in a2 -> only first occurrence at index 0 counts)
    a1_1, a2_1 = [2, 1, 2, 3, 4], [2, 1, 2]
    print(f"Input: a1 = {a1_1}, a2 = {a2_1}")
    print(f"Output: {sol.relativeSort(a1_1, a2_1)}\n")  # Expected: [2, 2, 1, 3, 4]

    # Example 2
    a1_2, a2_2 = [4, 1, 3, 3, 2], [3, 1]
    print(f"Input: a1 = {a1_2}, a2 = {a2_2}")
    print(f"Output: {sol.relativeSort(a1_2, a2_2)}")  # Expected: [3, 3, 1, 2, 4]