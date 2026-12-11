class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        ans = []
        count = Counter(nums).most_common()
        i = 0
        for num,c in count:
            if i==k:
                break
            ans.append(num)
            i+=1
        return ans
        