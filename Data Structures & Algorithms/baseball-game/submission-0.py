class Solution:
    def calPoints(self, operations: List[str]) -> int:
        tech = []
        for i in range(len(operations)):
            index = len(tech)
            try:
                tech.append(int(operations[i]))
            except ValueError:
                pass
            if operations[i] == 'D':
                tech.append(2 * tech[index-1])
            elif operations[i] == '+':
                tech.append(tech[index-2] + tech[index-1])
            elif operations[i] == 'C':
                tech.pop()
        return sum(tech)
                

        