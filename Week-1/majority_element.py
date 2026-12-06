#Using Bruteforce
class Solution(object):
    def majorityElement(self, nums):
        majority_count = 0
        majority_element = 0
        for i in nums:
            if nums.count(i) > majority_count:
                majority_count = nums.count(i)
                majority_element = i
        return majority_element

nums = [2,2,1,1,1,2,2]
obj = Solution()
obj.majorityElement(nums)
print(obj.majorityElement(nums))

class Solution(object):
    def majorityElement(self, nums):
        count = {}
        for i in nums:
            count[i] = count.get(i,0) + 1
        for i in count:
            if count[i] > len(nums)//2:
                return i

nums = [2,2,1,1,1,2,2,1,1,1,1,2]
obj = Solution()
obj.majorityElement(nums)
print(obj.majorityElement(nums))