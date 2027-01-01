class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        store = {')': '(', '}': '{', ']': '['}

        for char in s:
            if char in store.values():
                stack.append(char)

            else:
                if not stack or stack[-1] != store[char]:
                    return False

                stack.pop()

        return len(stack) == 0