class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        Scount = Counter(s)
        Tcount = Counter(t)

        for i in Scount.keys():
            if Scount[i] != Tcount[i]:
                return False

        return True
        