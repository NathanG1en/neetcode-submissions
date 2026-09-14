# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        '''
        [0, n-1, 1, n-2, 2, n-3, ... ]

        [0, 1, 2, 3, 4, 5, 6]

        i would like to get the end of the list and start from the front 
        and point like 
        0 -> n-1 -> 1 -> n-2
        '''

        if not head or not head.next: 
            return 

        slow, fast = head, head 
        prev_mid = None
        # find middle
        while fast and fast.next:
            prev_mid = slow
            slow = slow.next
            fast = fast.next.next

        # reverse second half ( use slow as mid point)

        prev = None
        curr = slow.next
        slow.next = None  # cut list, keep middle in first half

        while curr: 
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        #[6, 5, 4]

        # assign pointers
        first, second = head, prev


        while first and second:

            temp1 = first.next
            temp2 = second.next

            first.next = second
            second.next = temp1

            first = temp1
            second = temp2
            
        
            



