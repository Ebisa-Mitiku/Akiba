class Solution:
    def maxCoins(self, piles: list[int]) -> int:
        piles.sort()
        n,ans=len(piles)//3,0

        for i in range(len(piles)-n):
            if i%2==0:
                ans+=piles[i+n]
        return ans


        