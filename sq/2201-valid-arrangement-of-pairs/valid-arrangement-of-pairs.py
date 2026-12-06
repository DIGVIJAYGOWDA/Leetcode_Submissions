import collections

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adjacencyMatrix = collections.defaultdict(list)
        inDegree, outDegree = collections.defaultdict(int), collections.defaultdict(int)

        for start, end in pairs:
            adjacencyMatrix[start].append(end)
            outDegree[start] += 1
            inDegree[end] += 1

        startNode = -1

        for node in outDegree:
            if outDegree[node] == inDegree[node] + 1:
                startNode = node
                break

        if startNode == -1:
            startNode = pairs[0][0]

        nodeStack, arrangement = [startNode], []

        while nodeStack:
            node = nodeStack[-1]

            if adjacencyMatrix[node]:
                nextNode = adjacencyMatrix[node].pop()
                nodeStack.append(nextNode)
            else:
                arrangement.append(node)
                nodeStack.pop()

        arrangement.reverse()

        return [[arrangement[i - 1], arrangement[i]] for i in range(1, len(arrangement))]
