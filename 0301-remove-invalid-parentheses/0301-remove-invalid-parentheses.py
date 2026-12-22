class Solution:
    def removeInvalidParentheses(self, s: str) -> list[str]:
        #use the concept of backtracking to solve this 
        openremove=0
        closeremove=0
        #traverse through the given s
        for ch in s:
            if(ch=="("):
                openremove+=1
            elif(ch==")"):
                if(openremove>0):
                    openremove-=1
                else:
                    closeremove+=1
        res=set()
        #now the next step is to apply the concept of backtracking here
        def backtrack(ind,balance,openremove,closeremove,path):
            if(ind==len(s)):
                if(balance==0 and openremove==0 and closeremove==0):
                    res.add(path)
                return 
            ch=s[ind]
            if(ch=="("):
                if(openremove>0):
                    backtrack(ind+1,balance,openremove-1,closeremove,path)
                #the other case is to consider that character
                backtrack(ind+1,balance+1,openremove,closeremove,path+ch)
            elif(ch==")"):
                if(closeremove>0):
                    backtrack(ind+1,balance,openremove,closeremove-1,path)
                #now the other case is to consider the charatcer
                if(balance>0):
                    backtrack(ind+1,balance-1,openremove,closeremove,path+ch)
            else:
                #now this is the case where there is no open and no close remove
                backtrack(ind+1,balance,openremove,closeremove,path+ch)
        backtrack(0,0,openremove,closeremove,"")
        return list(res)

            

    
        
        