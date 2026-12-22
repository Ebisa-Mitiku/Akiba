class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        freq=Counter(arr1)
        ans=[]
        for i in range(len(arr2)):
            ans.extend([arr2[i]]*freq[arr2[i]])
        leftOver=[]

        for key in freq:
            if key not in ans:
                leftOver.extend([key]*freq[key])
        leftOver.sort()
        return ans+leftOver