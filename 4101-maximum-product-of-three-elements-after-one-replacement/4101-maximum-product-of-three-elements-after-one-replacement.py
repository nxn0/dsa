class Solution:
    def maxProduct(self, nums: List[int]) -> int:
            f=s=0
            for x in nums:
                v=abs(x)
                if v>f:
                    f,s=v,f
                elif v> s:
                    s=v
            return f*s*100000

        