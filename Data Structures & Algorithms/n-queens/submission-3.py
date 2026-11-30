class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:

        board=[["."]*n for i in range(n)]
        res=[]

        
        def issafe(r,c):
            row=r-1
            while row>=0:
                if board[row][c]=="Q":
                    return False

                row-=1

            row=r-1
            col=c-1

            while row>=0 and col>=0:
                if board[row][col]=="Q":
                    return False

                row-=1
                col-=1

            row=r-1
            col=c+1

            while row>=0 and col<n:
                if board[row][col]=="Q":
                    return False

                row-=1
                col+=1

            return True

        def backtrack(r):

            if r==n:
                copy=["".join(z) for z in board]
                res.append(copy)
                return 

            for c in range(n):
                if issafe(r,c):
                    board[r][c]="Q"
                    backtrack(r+1)
                    board[r][c]="."

        backtrack(0)
        return res
        



        