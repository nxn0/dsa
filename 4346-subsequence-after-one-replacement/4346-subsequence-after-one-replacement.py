class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        if len(s) > len(t):
            return False
        a,b=0,0
        for ch in t:
            b=max(a+1,b+1 if b<len(s) and ch==s[b] else b)
            if a<len(s) and ch==s[a]:
                a+=1
        return b>=len(s)