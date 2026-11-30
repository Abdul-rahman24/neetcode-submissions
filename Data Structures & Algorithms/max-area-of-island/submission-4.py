class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        

        rows=len(grid)
        cols=len(grid[0])

        visited=[[False]*cols for i in range(rows)]

        
        count=0

        def dfs(row,col):

            if row<0 or row>=rows or col<0 or col>=cols:
                return 0

            if grid[row][col]==0:
                return 0

            if visited[row][col]==True:
                return 0

            visited[row][col]=True
            temp=1

            temp+=dfs(row-1,col)
            temp+=dfs(row+1,col)
            temp+=dfs(row,col+1)
            temp+=dfs(row,col-1)

            return temp
            

        for row in range(rows):
            for col in range(cols):

                if grid[row][col]==0:
                    continue

                if grid[row][col]==1 and not visited[row][col]:
                    

                    area=dfs(row,col)

                    count=max(area,count)

        return count

        
        