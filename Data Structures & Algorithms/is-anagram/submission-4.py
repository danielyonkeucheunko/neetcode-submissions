class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        smap = {}
        tmap = {}

        for ch in s:
            if ch not in smap:
                smap[ch] = 0
            smap[ch] += 1

        for ch in t:
            if ch not in tmap:
                tmap[ch] = 0
            tmap[ch] += 1

        return smap == tmap