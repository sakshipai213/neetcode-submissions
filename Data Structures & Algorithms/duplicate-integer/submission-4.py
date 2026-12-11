class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        arr1=[]
        for i in nums:
            if i not in arr1:
                arr1.append(i)
            else:
                return True
        return False
        