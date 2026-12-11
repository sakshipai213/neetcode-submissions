class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict1={}
        for i in nums:
            if i not in dict1:
                dict1[i]=1
            else:
                dict1[i]+=1

        sorted_arr=sorted(dict1.items(),key=lambda x:x[1],reverse="True")
        ans=[]
        for i in range(k):
            ans.append(sorted_arr[i][0])
        return ans

        