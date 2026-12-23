class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) <= 1:
            return False
        
        if len(s) % 2 != 0:
            return False
        
        char_stack = []
        closed_set = {'}',']',')'}
        
        for i in s:
            if i not in closed_set:
                char_stack.append(i)
            else:
                if len(char_stack) == 0:
                    return False
                checking = char_stack.pop()
                if i == '}' and checking != '{':
                    return False
                elif i == ']' and checking != '[':
                    return False
                elif i == ')' and checking != '(':
                    return False
        
        if len(char_stack) != 0:
            return False
        return True