class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for letter in s:
            if letter in "({[":
                stack.append(letter)
            else:
                if not stack:
                    return False
                topval = stack[-1]
                if topval == "(" and letter == ")":
                    stack.pop()
                    continue
                elif topval == "[" and letter == "]":
                    stack.pop()
                    continue
                elif topval == "{" and letter == "}":
                    stack.pop()
                    continue
                else:
                    return False

        return not stack
        