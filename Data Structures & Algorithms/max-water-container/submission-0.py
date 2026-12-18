class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        j = len(heights) - 1
        max_size = 0

        while i != j:
            max_size = max(min(heights[i], heights[j]) * (j - i), max_size)

            if heights[i] > heights [j]:
                j -= 1
            else:
                i += 1

        return max_size