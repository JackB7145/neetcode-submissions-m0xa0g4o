class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        def dfs(idx, temp):
            if idx >= len(nums):
                res.append(temp[:])
                return 
            
            dfs(idx+1, temp)
            dfs(idx+1, temp+[nums[idx]])
        
        dfs(0, [])
        return res