class Solution:
    def isPalindrome(self, s: str) -> bool:
        ans = [c.lower() for c in s if c.isalnum()]
        left = 0
        right = len(ans) - 1
        while left < right:
            if ans[left] == ans[right]:
                left += 1
                right -= 1
            else:
                return False
        return True
