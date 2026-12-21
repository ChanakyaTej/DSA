class Solution:
    def reverseWords(self, s: str) -> str:
        ss=[]
        ss=s.split(" ")
        i=0
        j=len(ss)-1
        while i<j:
            temp=ss[i]
            ss[i]=ss[j]
            ss[j]=temp
            i=i+1
            j=j-1
        ss=[i for i in ss if i!=""]
        return " ".join(ss)