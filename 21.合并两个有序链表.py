#
# @lc app=leetcode.cn id=21 lang=python
#
# [21] 合并两个有序链表
#

# @lc code=start
# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeTwoLists(self, list1, list2):
        """
        :type list1: Optional[ListNode]
        :type list2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if list1 is None:
            return list2
        if list2 is None:
            return list1

        head1 = list1
        list2 = list2
        dummy= ListNode(0) # 先初始化为list1，再根据大小将list2合并过来
        output=dummy
        # ListNode(head1.val if head1.val > list2.val else list2.val) # 初始化
        while list1 and list2:
            if list1.val < list2.val:
                output.next = list1
                list1 = list1.next
            else:
                output.next = list2
                list2 = list2.next
            output = output.next
        output.next = list1 if list1 is not None else list2
        return dummy.next
             
            #  if list2.val < head1.val:
                # list2中的值插入到head1当前值之前
# def print_list(list):
#     while list:
#         print(list.val)
#         list = list.next

# if __name__ =='__main__':
#     list1 = ListNode(1,ListNode(2,ListNode(4)))
#     list2 = ListNode(1,ListNode(3,ListNode(4)))
#     Solution().mergeTwoLists(list1,list2)

# @lc code=end

