class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashMap={}
        for i in range(len(nums)):
            ele=nums[i]
            remainder=target-ele
            if remainder in hashMap.keys():
                return [hashMap[remainder], i]
            else:
                hashMap[ele]=i
        return [-1,-1]