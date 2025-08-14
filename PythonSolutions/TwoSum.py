from typing import List

# [[3, 2, 4], 6]
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #return location of target
        mp={}
        for i, v in enumerate(nums):
            # print(v, mp)
            complement   = target-v
            if complement in mp:
                return [mp[complement], i]
            else:
                mp[v]=i



# sol=Solution()

# # res=sol.twoSum([3, 2, 4], 6)
# res=sol.twoSum([1, 5, 8, 10, 13, 17, 20, 25, 30, 35], 18)
# print(res)
