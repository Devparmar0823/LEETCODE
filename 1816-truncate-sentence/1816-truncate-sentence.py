class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        count_space=0
        output=""
        i=0
        while count_space!=k and i<len(s):
            if s[i]==" ":
                count_space+=1
                if count_space==k:
                    break
                output+=s[i]
                i+=1
            else:
                output+=s[i]
                i+=1
        return output