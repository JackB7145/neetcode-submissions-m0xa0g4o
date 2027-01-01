class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        temp = []
        def traverse(idx, total):
            if total == 0:
                res.append(temp[:])
                return 

            if total < 0 or idx >= len(nums):
                return 

            temp.append(nums[idx])
            traverse(idx, total-nums[idx])
            temp.pop()
            traverse(idx+1, total)

        traverse(0, target)
        return res