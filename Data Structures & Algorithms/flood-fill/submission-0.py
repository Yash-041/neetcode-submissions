class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        
        def dfs(i,j,color,initial_color,image,r,c):
            if i<0 or i>=r or j<0 or j>=c:
                return
            if image[i][j]!=initial_color or image[i][j]==color:
                return 
            image[i][j]=color
            dfs(i+1,j,color,initial_color,image,r,c)
            dfs(i,j+1,color,initial_color,image,r,c)
            dfs(i-1,j,color,initial_color,image,r,c)
            dfs(i,j-1,color,initial_color,image,r,c)
        
        if image[sr][sc]==color:
            return image
        
        r=len(image)
        c=len(image[0])
        initial_color=image[sr][sc]
        dfs(sr,sc,color,initial_color,image,r,c)

        return image