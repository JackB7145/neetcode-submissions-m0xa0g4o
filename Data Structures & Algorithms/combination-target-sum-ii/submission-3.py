class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        temp = []
        candidates.sort()
        def traverse(idx, total):
            if total == 0:
                res.append(temp[:])
                return 

            if total < 0 or idx >= len(candidates):
                return 

            temp.append(candidates[idx])
            traverse(idx+1, total-candidates[idx])

            while idx + 1 < len(candidates) and candidates[idx] == candidates[idx+1]:
                idx += 1

            temp.pop()
            traverse(idx+1, total)

        traverse(0, target)
        return res