class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        def dfs(i,curr):
            if i == len(nums):
                res.append(curr[:])
                return
            dfs(i + 1,curr + [nums[i]])
            dfs(i + 1,curr)
        res = []
        dfs(0,[])
        return res