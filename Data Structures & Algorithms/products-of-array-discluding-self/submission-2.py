class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result_pre = []
        result_suf = []
        pre = 1
        suf = 1
        for i in range(len(nums)):
            if i == 0:
                pre = 1
            else:
                pre *= nums[i-1]
            result_pre.append(pre)
        
        for i in range(len(nums)-1,-1,-1):
            if i == len(nums)-1:
                suf = 1
            else:
                suf *= nums[i+1]
            result_suf.append(suf)
        result_suf.reverse()
        result = []
        for i in range(len(nums)):
            ans = result_pre[i]*result_suf[i]
            result.append(ans)
        return result