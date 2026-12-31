class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        big = -1
        for i in range(len(arr) - 1, -1, -1):
            if big > arr[i]:
                arr[i] = big                  
            else:
                temp = arr[i]
                arr[i] = big
                big = temp
        return arr
        