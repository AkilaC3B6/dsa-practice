class Solution(object):
    def twoSum(self, nums, target):
        for i in range (len(nums)):
            for j in range (i+1, len(nums)):
                if  nums[i] + nums[j] == target:
                    return([i,j])

class Solution(object):
    def twoSum(self,nums,target):
        hashmap = {}
        for i in range (len(nums)):
            complement = target - nums[i]
            if complement in hashmap:
                return [i, hashmap[complement]]
            hashmap[nums[i]]=i

class Solution(object):
    def containsDuplicate(self, nums):
        for i in range (len(nums)):
            for j in range (i+1, len(nums)):
                if  nums[i] == nums[j]:
                    return True
        return False

class Solution(object):
    def containsDuplicate(self, nums):
        seen = set()
        for i in nums:
            if i in seen:
                return True
            seen.add(i)
        return False

class Solution(object):
    def isAnagram(self, s, t):
        if sorted(s) == sorted(t):
            return True
        return False

class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        count = {}
        for char in s:
            count[char] = count.get(char, 0) + 1
        for char in t:
            if char not in count or count[char] == 0:
                return False
            count[char] -= 1 
        return True

class Solution(object):
    def groupAnagrams(self, strs):
        dict = {}
        for word in strs:
            key = tuple(sorted(word))
            if key not in dict:
                dict[key] = []
            dict[key].append(word)
        return list(dict.values())