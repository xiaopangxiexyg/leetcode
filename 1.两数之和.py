'''
Author: xiaopangxiexyg 11489437+xiaopangxiexyg@user.noreply.gitee.com
Date: 2025-12-23 11:38:32
LastEditors: xiaopangxiexyg 11489437+xiaopangxiexyg@user.noreply.gitee.com
LastEditTime: 2025-12-23 12:02:09
FilePath: /leetcode/home/xyg/.leetcode/1.两数之和.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
#
# @lc app=leetcode.cn id=1 lang=python
#
# [1] 两数之和
#

# @lc code=start
class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        # 创建一个字典存储列表，没找到就先添加到字典，找到了就直接返回
        # 键是数字，值是索引
        seen = {}
        for i,num in enumerate(nums):
            need = target - num
            if need in seen:
                return i,seen[need]
            seen[num] = i
# @lc code=end

