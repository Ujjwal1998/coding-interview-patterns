from collections import deque

INPUT = [[2, 4, 6, 8, 10], [1, 3, 5, 7, 9], [1, 2, 3, 4]]
OUTPUT = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


def merge_k_sorted_lists(lists):
    res = deque(lists[0])
    for i in range(1, len(lists)):
        current = lists[i]
        ptr1 = 0
        ptr2 = 0
        while ptr1 < len(res) and ptr2 < len(current):
            elem1 = res[ptr1]
            elem2 = current[ptr2]
            if elem2 <= elem1:
                res.insert(ptr1, elem2)
                ptr2 += 1
            elif elem1 < elem2:
                ptr1 += 1
        if ptr2 == len(current):
            continue
        if ptr1 == len(res):
            while ptr2 < len(current):
                res.append(current[ptr2])


merge_k_sorted_lists(INPUT)


# TC: (N * K^2), K is the number of lists and N is the size of the list
