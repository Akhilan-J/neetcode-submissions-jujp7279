class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        digit_to_letters = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }
        if not digits:
            return []
        def dfs(i,curr):
            if i == len(digits):
                res.append("".join(curr))
                return
            
            for child in digit_to_letters[digits[i]]:
                dfs(i+1,curr+[child,])
        res = []

        dfs(0,[])
        return res