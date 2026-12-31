class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        result = []
        def solve(ind,xor1):
            if ind>=len(nums):
                result.append(xor1)
                return
            xor2 = xor1^nums[ind]
            solve(ind+1,xor2)
            xor2 = xor1
            solve(ind+1,xor2)
        solve(0,0)
        return sum(result)

        