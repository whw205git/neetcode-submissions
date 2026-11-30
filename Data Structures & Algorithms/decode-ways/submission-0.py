class Solution:
    def numDecodings(self, s: str) -> int:
        prev1 = 1
        prev2 = 1

        # at each char, either take one or two characters
        for i, c in enumerate(s):
            current = 0
            # 0 is not valid as single digit decoding
            if c != "0":
                current += prev1            
            if i-1>= 0 and 10 <= int(s[i-1:i+1]) <= 26:
                current += prev2
            prev2 = prev1
            prev1 = current

        return prev1
