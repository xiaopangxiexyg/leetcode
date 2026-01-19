# 数组
# arr = [1, 2, 3]
# 连续内存，需要下角标访问，插入删除中间元素很慢
# 链表
# 1 -> 2 -> 3 -> None
# 节点 + 指针：不连续内存，只能从头访问，插入删除节点很快
class ListNode:
    def __init__(self, val, next=None):
        self.val = val # 存数据
        self.next = next # 指向下一个节点
a = ListNode(1)
b = ListNode(2)
c = ListNode(3)
# 把节点串起来=链表
a.next = b 
b.next = c
# 遍历链表 = 一个指针一路往 next 走
def print_list(head):
    cur = head
    while cur:
        print(cur.val, end=" -> ")
        cur = cur.next
    print("None")
head = ListNode(1, ListNode(2, ListNode(3)))
print_list(head)

