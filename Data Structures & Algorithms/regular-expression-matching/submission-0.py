
class Solution:

    def isMatch(self, s: str, p: str) -> bool:
        memo = {}        

        def dp(i: int, j: int) -> bool:
            if (i, j) in memo:
                return memo[(i, j)]

            # base case, both pattern and string reached the end
            if j == len(p):
                return i == len(s)

            # does first character match
            first_match = i < len(s) and (s[i] == p[j] or p[j] == ".")
            
            # handle wildcard
            if j+1 < len(p) and p[j+1] == "*":
                # if first character does not match, skip over <>* pattern.
                ans = (first_match and dp(i+1, j)) or dp(i, j+2)
            else:
                ans = first_match and dp(i+1, j+1)

            memo[(i, j)] = ans
            return ans

        return dp(0, 0)
