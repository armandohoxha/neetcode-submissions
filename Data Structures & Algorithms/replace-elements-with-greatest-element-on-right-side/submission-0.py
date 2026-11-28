class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        new_list = []
        for i in range(len(arr)):
            if i == len(arr) - 1:
                new_list.append(-1)
            else:
                new_list.append(max(arr[i+1:]))
        return new_list

        