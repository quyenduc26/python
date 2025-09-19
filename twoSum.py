#Input: nums = [2,7,11,15], target = 9
#Output: [0,1]

def twoSum(nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        hashmap = {}
        for i in range(len(nums)):
            hashmap[nums[i]] = i
        for i in range(len(nums)):
            complement = target - nums[i]
            if(complement in hashmap and hashmap[complement] != i):
                return [i, hashmap[complement]]
        return []
