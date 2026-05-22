class Solution:
    def palindromeTest(self, s: str) -> bool:
        cleaned_string = ""
        for char in s:
            if char.isalnum():
                cleaned_string += char.lower()
        reversed_string = cleaned_string[::-1]
        return cleaned_string == reversed_string

solver = Solution()
print(solver.palindromeTest("Was it a car or a cat I saw"))