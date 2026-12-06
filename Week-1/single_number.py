class Solution(object):
    def singleNumber(self, nums):
        result = 0
        for i in nums:
            result = result ^ i
        return result

nums = [7,2,1,2,7]
obj = Solution()
obj.singleNumber(nums)
print(obj.singleNumber(nums))

#Using set
class Solution(object):
    def singleNumber(self, nums):
        seen = set()
        for i in nums:
            if i in seen:
                seen.remove(i)
            else:
                seen.add(i)
        return seen.pop()

nums = [7,2,6,2,7]
obj = Solution()
obj.singleNumber(nums)
print(obj.singleNumber(nums))

# Using hashmap
class Solution(object):
    def singleNumber(self,nums):
        count = {}
        for i in nums:
            count[i] = count.get(i,0) + 1
        for j in count:
            if count[j] == 1:
                return j

# Using bruteforce
class Solution(object):
    def singleNumber(self,nums):
        for num in nums:
            if nums.count(num) == 1:
                return  num

nums = [7,2,3,2,7]
obj = Solution()
obj.singleNumber(nums)
print(obj.singleNumber(nums))