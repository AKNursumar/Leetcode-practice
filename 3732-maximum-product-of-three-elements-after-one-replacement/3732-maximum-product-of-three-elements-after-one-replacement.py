class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)
        return max((math.prod(nums[:2])*(10**5)),(math.prod(nums[n-2:n])*(10**5)),(nums[0]*nums[-1]*(10**5)),(nums[0]*nums[-1]*(-10**5)))

        