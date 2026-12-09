class Solution:
    def isValid(self, s: str) -> bool:
        opentoclose = {"(":")","[":"]","{":"}"}
        stack = []
        for bracket in s:
            if bracket in opentoclose:
                stack.append(bracket)
            else:
                if not stack:
                    return False

                top = stack.pop()
                if opentoclose[top] != bracket:
                    return False
            
        return len(stack) == 0

            