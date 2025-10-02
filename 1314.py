class Solution1314:
    def matrixBlockSum(self, mat: List[List[int]], k: int) -> List[List[int]]:
        
        s1=s2=l1=l2=0
        r=len(mat)
        c=len(mat[0])
        #提前构建好persum
        self.presum=[[0]*(c+1) for _ in range(r+1)]
        for i in range(1,r+1):
            for j in range (1,c+1):
                self.presum[i][j]=self.presum[i][j-1]+self.presum[i-1][j]-self.presum[i-1][j-1]+mat[i-1][j-1]

        res=[[0]*c for _ in range(r)]
        for i in range(r):
            for j in range(c):
                x1=max(0,i-k)
                y1=max(0,j-k)
                x2=min(i+k,r-1)
                y2=min(j+k,c-1)
                res[i][j]=self.sumregion(x1,y1,x2,y2)
        return res

    def sumregion(self,x1:int,y1:int,x2:int,y2:int)->int:
        return (self.presum[x2+1][y2+1]-self.presum[x1][y2+1]-self.presum[x2+1][y1]+self.presum[x1][y1])


# 这个题目用的是二维前缀和
#首先构建好二维前缀和presum
#要在main函数中首先把presum生成好
#前缀和多一行一列是为了让所有下标合法化，避免边界判断，让公式更优雅。
#presum[i][j]=左边+上边-左上+当前值 因为presum多一行一列，所以计算当前值要减1
#然后计算区域和 计算区域和的公式是全部-左下-右上+左上 因为矩阵中的值对应persum要加1
#所以计算区域和的时候要把所有的下标都+1



        