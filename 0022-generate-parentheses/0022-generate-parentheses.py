class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        brackets = [""]*(2*n)
        result = []
        def solve(ind,total,brackets):
            if ind>=len(brackets):
                if total==0:
                    result.append("".join(brackets))
                return
            
            if total>len(brackets)//2:
                return

            elif total<0:
                return
            
            brackets[ind] = "("
            s = total+1
            solve(ind+1,s,brackets)

            brackets[ind] = ")"
            s = total-1
            solve(ind+1,s,brackets)

        solve(0,0,brackets)
        return result

