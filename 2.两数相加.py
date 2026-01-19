#
# @lc app=leetcode.cn id=2 lang=python
#
# [2] 两数相加
#

# @lc code=start
# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        dummy = ListNode(0)
        tail = dummy
        carry = 0
        while l1 or l2 or carry:
            x = l1.val if l1 else 0
            y = l2.val if l2 else 0
            s = x + y + carry
            digit = s%10
            carry = s//10
            tail.next = ListNode(digit)
            tail = tail.next
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
        return dummy.next
    
# if __name__ == '__main__':
#     l1 = [2,4,3]
#     l2 = [5,6,4]
#     l1 = ListNode(2,ListNode(4,ListNode(3)))
#     l2 = ListNode(5,ListNode(6,ListNode(4)))
#     answer = Solution().addTwoNumbers(l1,l2)
#     print(answer)
  
# @lc code=end

