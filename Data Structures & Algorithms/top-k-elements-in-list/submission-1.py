class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        my_counter = Counter(nums) # nums, frequency 

        heap = [(-freq, num) for num, freq in my_counter.items()]
        heapq.heapify(heap)

        top_k = [heapq.heappop(heap)[1] for i in range(k)]
        return top_k












        # # dict w/ num : freq
        # counter = Counter(nums)

        # # heapq to make a heap 
        # heap = [(-freq, num) for num, freq in counter.items()] # counter.items -> {num: freq}
        # heapq.heapify(heap)

        # # make top k list
        # top_k = [heapq.heappop(heap)[1] for i in range(k)]

        # return top_k 