class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        lst_names=[]
        for name, height in sorted(zip(names, heights), key=lambda x: x[1], reverse=True):
            lst_names.append(name)
        return lst_names



        