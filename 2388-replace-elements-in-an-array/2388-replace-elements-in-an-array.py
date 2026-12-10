class Solution:
    def arrayChange(self, nums: list[int], op: list[list[int]]) -> list[int]:
        tr = dict()
        for x,y in reversed(op):
            tr[x] = tr.get(y,y)
        for i,x in enumerate(nums):
            nums[i] = tr.get(x,x)
        return nums

        
