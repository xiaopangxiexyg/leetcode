#
# @lc app=leetcode.cn id=26 lang=python3
#
# [26] 删除有序数组中的重复项
#

# @lc code=start
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        slow = 0
        for fast in range(1,len(nums)):
            if nums[slow] != nums[fast]: # slow不变，fast往后移，不更新元素值
                # slow往后移，fast往后移，更新元素值
                slow = slow+1
                nums[slow] = nums[fast] 
            fast = fast + 1
        return slow+1

# 1 2 2 3 4 
# . .       slow!=fast nums[1] = 2
#   . .     slow==fast 
#   .   .   slow!=fast nums[2] = 3
#     .   . slow!=fast nums[3] = 4

# 1 1 1 2
# . .     slow==fast
# .   .   slow==fast
# .     . slow!=fast nums[slow+1] = nums[fast]
# @lc code=end

