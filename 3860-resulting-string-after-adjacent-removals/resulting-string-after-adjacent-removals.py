class Solution:
    def resultingString(self, s: str) -> str:
        s=list(s)
        st=[]
        for j in  range(len(s)):
            if len(st)>0 and abs(ord(st[-1])-ord(s[j])) in (1,25):
                st.pop()
            else:
                st.append(s[j])
        st="".join(st)
        return st 