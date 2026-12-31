class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        maximum = -1
        temp = 0
        for i in range(len(arr) -1, -1, -1):
            if arr[i] > maximum:
                temp = arr[i]
                arr[i] = maximum
                maximum = temp
            else:
                arr[i] = maximum
        return arr

        