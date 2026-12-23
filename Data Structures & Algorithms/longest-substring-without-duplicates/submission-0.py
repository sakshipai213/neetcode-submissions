class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left=0
        right=0
        freq={}
        length=0
        while right<len(s):#tmmzuxt
            ch=s[right]
            if ch in freq and freq[ch]>=left:#to check whethera prev seen duplicate character is still inside your current window...for eg tmmzuxt, here mzux....when at t, left is at 2 and right is at t, it sees that t is in freq at 0 but not in our current window, so we include that in our current window, left=freq[ch]+1 when we do that, left which was initially at m, it will come back to mmzuxt(m gets repeated its wrong), so we check if freq[ch]>left...... here left=2 and t=0 so we dont let left jump backward

               left=freq[ch]+1
            freq[ch]=right
            length=max(length,right-left+1)
            right+=1
        return length 


        