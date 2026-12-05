class Solution(object):
    def isPalindrome(self, s):
        plain = re.sub(r'[^a-zA-Z0-9]','',s)
        plain = plain.lower()
        reverse = plain[::-1]
        if reverse == plain:
            return  True
        else:
            return  False

class Solution(object):
    def isPalindrome(self, s):
        plain = re.sub(r'[^a-zA-Z0-9]', '', s)
        plain = plain.lower()
        reverse = plain[::-1]
        return plain == reverse

class Solution(object):
    def isPalindrome(self,s):
        left = 0
        right = len(s)-1
        while left < right:
            if not s[left].isalnum():
                left += 1
                continue
            if not s[right].isalnum():
                right -= 1
                continue
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return  True