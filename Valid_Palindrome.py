#A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.
#Given a string s, return true if it is a palindrome, or false otherwise.

class Solution:
    def isPalindrome(self, s: str) -> bool:
        s1=s.lower()
        for i in s1:
            if not i.isalnum():
                s1 = s1.replace(i, "")
        return s1==s1[::-1]
