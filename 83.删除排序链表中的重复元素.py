#
# @lc app=leetcode.cn id=83 lang=python
#
# [83] 删除排序链表中的重复元素
#

# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    
    def deleteDuplicates(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        cur = head # 移动cur指针实现删除
        if cur is None or cur.next is None:
            return cur
        while cur and cur.next:
            if cur.val == cur.next.val:
                cur.next = cur.next.next   # 删除重复节点
            else:
                cur = cur.next             # 不重复就前进

        return head
        
        
# @lc code=end

