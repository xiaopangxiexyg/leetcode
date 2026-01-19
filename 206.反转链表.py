#
# @lc app=leetcode.cn id=206 lang=python
#
# [206] 反转链表
#

# @lc code=start
# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        from_front = head # 1->2->3->4->5
        from_back = None
        while from_front:
            nex = from_front.next # ->2->3->4->5 # 二:->3->4->5 # 三:->4->5 # 四：暂存
            from_front.next = from_back # 1 -> None # 二: 2->1->None # 三:->3->2->1->None # 倒转
            from_back = from_front # 1 -> None # 二: 2->1->None # 三:->3->2->1->None # 倒转结果
            from_front = nex # 2->3->4->5 # 二:->3->4->5 # 三:->4->5 # 更新待翻转结果
        return from_back


        
# @lc code=end

