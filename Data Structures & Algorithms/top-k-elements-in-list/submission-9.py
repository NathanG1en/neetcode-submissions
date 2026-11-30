class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        nums_dict = Counter(nums)
        my_heap = []
        ans = []

        for num, count in nums_dict.items(): 
            heapq.heappush(my_heap, (-count, num))

        for _ in range(k):
            ans.append(heapq.heappop(my_heap)[1])

        return ans