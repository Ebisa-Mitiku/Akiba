class Solution:
    def pancakeSort(self, arr: list[int]) -> list[int]:
        sortedArray,ans = sorted(arr),[]

        def reverse(arr, n):
            return arr[:n][::-1] + arr[n:]

        currMax = max(arr)
        while arr != sortedArray:
            n = arr.index(currMax) + 1
            ans.append(n)
            arr = reverse(arr, n)
            ans.append(arr[0])
            arr = reverse(arr, arr[0])
            currMax -= 1
        return ans
