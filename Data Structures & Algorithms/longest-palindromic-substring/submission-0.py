class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        res, res_length = 0, 0
        for i, c in enumerate(s):
            # odd length
            k = 0
            while i-k >= 0 and i+k < n and s[i-k]==s[i+k]:
                if 2*k+1 > res_length:
                    res = i-k
                    res_length = 2*k+1
                #print(f"i {i} k {k} s[i-k] {s[i-k]} s[i+k] {s[i+k]}")
                k += 1
            # even length
            k = 0
            while i-k >= 0 and i+k+1 < n and s[i-k]==s[i+k+1]:
                if 2*(k+1) > res_length:
                    res = i-k
                    res_length = 2*(k+1)
                k += 1
        # print(f"res {res} res_length {res_length}")
        return s[res:res+res_length]


        