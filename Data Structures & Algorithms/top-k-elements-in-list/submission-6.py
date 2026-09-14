import heapq
# is a min heap by default 
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''
        we want to make a max heap and thhen loop through the top k 

        we want the max_heap to be based off the frequency, so I'll make a frequency map with COUnter() 
        or i'll do nums_dict[num].get(0, num + 1) i forgot the syntax 
        '''

        my_heap = []
        # 1:1, 2:2, 3:3
        nums_counter = Counter(nums)
        
        for num, count in nums_counter.items(): 
            heapq.heappush(my_heap, (-count, num) )

        ans = []
        for _ in range(k):
            ans.append(heapq.heappop(my_heap)[1])

        return ans