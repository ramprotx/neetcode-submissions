class Solution:
    def generatePossibleNextMoves(self, currentState: str) -> List[str]:
        out=[]
        for i in range(len(currentState) - 1):
            if currentState[i] == '+' and currentState[i+1] == '+':
                out.append(currentState[:i] + "--" + currentState[i+2:])

        return out