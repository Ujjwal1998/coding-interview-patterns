import heapq


class datastream:
    def __init__(self):
        self.minheap = []
        self.maxheap = []

    def insert(self, element):
        if not self.maxheap or -self.maxheap[0] < element:
            heapq.heappush(self.maxheap, -element)
        if element < -self.maxheap[0]:
            heapq.heappush(self.minheap, element)
        if len(self.maxheap) > len(self.minheap) + 1:
            heapq.heappush(self.minheap, -heapq.heappop(self.maxheap))
        elif len(self.maxheap) < len(self.minheap):
            heapq.heappush(self.maxheap, heapq.heappop(self.minheap))

    def find_median(self):
        if len(self.maxheap) == len(self.minheap):
            return -self.maxheap[0] + self.minheap[0] / 2
        return -self.maxheap[0]


nds = datastream()

nds.insert(1)
nds.insert(2)
nds.insert(3)
print(nds.find_median())
nds.insert(4)
print(nds.find_median())

# TC: Insert takes O(log N), N being the size of the datastream
#   :   Find take O(1)
