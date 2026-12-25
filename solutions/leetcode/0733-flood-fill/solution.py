class Solution:
    def floodFill(self, image, sr, sc, color):
        old = image[sr][sc]
        if old == color:
            return image
        stack = [(sr, sc)]
        image[sr][sc] = color
        while stack:
            r, c = stack.pop()
            for i, j in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)):
                if 0 <= i < len(image) and 0 <= j < len(image[0]) and image[i][j] == old:
                    image[i][j] = color
                    stack.append((i, j))
        return image
