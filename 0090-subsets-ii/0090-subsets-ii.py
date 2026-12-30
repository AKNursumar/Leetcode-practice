class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        result = []
        def solve(ind,subset):
            if ind>=len(nums):
                result.append(subset.copy())
                return
            subset.append(nums[ind])
            solve(ind+1,subset)
            subset.pop()
            while ind+1<len(nums) and nums[ind]==nums[ind+1]:
                ind+=1
            solve(ind+1,subset)
        solve(0,[])
        return result
        