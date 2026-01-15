# find_max should be O(1)
# we should be able to undo that is pop, and push when needed
#


class MaxStack:
    def __init__(self):
        self.main_stack = []
        self.max_stack = []

    def find_max(self):
        if len(self.max_stack) > 0:
            return self.max_stack[-1]

    def push(self, elem):
        cmax = self.max_stack[-1] if len(self.max_stack) > 0 else 0
        if elem > cmax:
            self.max_stack.append(elem)
        else:
            self.max_stack.append(cmax)
        self.main_stack.append(elem)

    def pop(self):
        if len(self.main_stack) == 0:
            return
        self.max_stack.pop()
        self.main_stack.pop()


ms = MaxStack()

print(ms.find_max())
ms.push(5)
ms.push(0)
ms.push(2)
ms.push(4)
ms.push(6)
ms.push(3)
ms.push(9)
print(ms.find_max())
ms.pop()
print(ms.find_max())
