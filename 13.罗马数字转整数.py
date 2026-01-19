'''
Author: xiaopangxiexyg 11489437+xiaopangxiexyg@user.noreply.gitee.com
Date: 2025-12-23 12:37:33
LastEditors: xiaopangxiexyg 11489437+xiaopangxiexyg@user.noreply.gitee.com
LastEditTime: 2025-12-23 12:55:00
FilePath: /leetcode/home/xyg/.leetcode/13.罗马数字转整数.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
#
# @lc app=leetcode.cn id=13 lang=python
#
# [13] 罗马数字转整数
#

# @lc code=start
class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        roma = {'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
        # 从左往右扫，如果小在大左就减反之就加
        ans = 0
        next = 0
        # for i,letter in enumerate(s):
        #     if i+1==len(s) or roma[letter] >= roma[s[i+1]]: # 左边大，加
        #         ans = ans + roma[letter]
        #     else:
        #         ans = ans - roma[letter]
        # return ans
        for letter in reversed(s):
            now = roma[letter]
            if now >= next:
                ans = ans+now
            else:
                ans = ans-now
            next = now
        return ans
        
        
# @lc code=end

