# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        # temp = head 
        # prev = None 
        # while temp is not None:
        #     next_node = temp.next 
        #     temp.next = prev 
        #     prev = temp 
        #     temp = next_node 
        # return prev
        if head is None or head.next is None:
            return head 
        new_head = self.reverseList(head.next)
        head.next.next = head 
        head.next = None 
        return new_head