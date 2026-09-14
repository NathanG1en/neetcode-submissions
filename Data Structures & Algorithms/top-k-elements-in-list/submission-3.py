class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        heap = []
        answer = []
        counter = {}

        for num in nums: 
            counter[num] = counter.get(num, 0) + 1
        
        for key, val in counter.items(): 
            heapq.heappush(heap, (-val, key))
        
        while len(answer) < k: 
            answer.append(heapq.heappop(heap)[1])

        return answer