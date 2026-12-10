class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        from typing import List
        index = {value: i for i, value in enumerate(nums)}

        for x, y in operations:
            i = index[x]
            nums[i] = y
            index[y] = i

        return nums