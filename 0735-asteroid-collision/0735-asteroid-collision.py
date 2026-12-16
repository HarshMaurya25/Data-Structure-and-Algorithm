class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []

        def sameDir(a):
            if len(stack) == 0:
                return True
            
            if a > 0 and stack[-1] > 0:
                return True
            elif a < 0 and stack[-1] < 0:
                return True
            elif a > 0 and stack[-1] < 0:
                return True
            return False

        for idx , a in enumerate(asteroids):
            # print(stack , a, sameDir(a))
            if sameDir(a):
                stack.append(a)
                continue
            
            if abs(a) > abs(stack[-1]):
                while len(stack) != 0 and stack[-1] > 0 and abs(a) > abs(stack[-1]):
                    stack.pop()
                
                if len(stack) == 0:
                    stack.append(a)
                    continue
                elif stack[-1] < 0:
                    stack.append(a)
                    continue
                elif abs(a) == abs(stack[-1]):
                    stack.pop()
                    continue
                elif abs(a) < abs(stack[-1]):
                    continue
                
            elif abs(a) == abs(stack[-1]):
                stack.pop()
            else:
                continue
    
        return stack