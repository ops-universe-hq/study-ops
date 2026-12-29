class Solution:
    def resultGrid(self, image, threshold):
        m,n = len(image),len(image[0])
        sums = [[0]*n for _ in image]
        count = [[0]*n for _ in image]
        for r in range(m-2):
            for c in range(n-2):
                block = [row[c:c+3] for row in image[r:r+3]]
                if any(abs(a-b)>threshold for line in block+list(zip(*block)) for a,b in zip(line,line[1:])):
                    continue
                avg = sum(map(sum,block))//9
                for i in range(r,r+3):
                    for j in range(c,c+3):
                        sums[i][j] += avg
                        count[i][j] += 1
        return [[sums[i][j]//count[i][j] if count[i][j] else image[i][j] for j in range(n)] for i in range(m)]
