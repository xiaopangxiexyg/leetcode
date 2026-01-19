#
# @lc app=leetcode.cn id=9 lang=python
#
# [9] 回文数
#

# @lc code=start
class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        if x < 0: # 负数不是
            return False
        if x%10 == 0 and x!=0: # 末位是0的不是
            return False
        # 倒着取一半的数字
        reverse = 0
        remain = x
        while reverse < remain:
            last_num = remain%10 # 个位数
            reverse = reverse*10 + last_num
            remain = remain // 10
        return reverse == remain or reverse//10 == remain
        
# @lc code=end

