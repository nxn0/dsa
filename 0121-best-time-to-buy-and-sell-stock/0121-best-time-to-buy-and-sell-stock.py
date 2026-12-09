class Solution:
    def maxProfit(self, pri: list[int]) -> int:
        m=0
        w=1 #m=min,w=max
        prof=0
        while w<len(pri):
            cprof=pri[w]-pri[m]
            if pri[m]<pri[w]:
                prof=max(cprof, prof)
            else:
                m=w
            w+=1
        return prof