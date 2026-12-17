class Solution:
    def isPathCrossing(self, path: str) -> bool:
        directions = { "N": (0,1) , "S": (0,-1) , "E": (1,0) , "W": (-1,0) }
        visited = {(0, 0)}
        x, y = 0, 0
        for i in path:
            dx, dy = directions[i]
            x += dx
            y += dy
            if (x, y) in visited:
                return True
            else:
                visited.add((x, y))
        return False

# class Solution:
#     def isPathCrossing(self, path: str) -> bool:
#         dir = {
#             'N': [0, 1],
#             'S': [0, -1],
#             'E': [1, 0],
#             'W': [-1, 0]
#         }

#         visit = set()
#         x, y = 0, 0

#         for c in path:
#             visit.add((x, y))
#             dx, dy = dir[c]
#             x, y = x + dx, y + dy
#             if (x, y) in visit:
#                 return True

#         return False

# class Solution:
#     def isPathCrossing(self, path: str) -> bool:
#         visit = set()
#         x, y = 0, 0
#         visit.add(self.hash(x, y))

#         for c in path:
#             if c == 'N':
#                 y += 1
#             elif c == 'S':
#                 y -= 1
#             elif c == 'E':
#                 x += 1
#             elif c == 'W':
#                 x -= 1

#             pos = self.hash(x, y)
#             if pos in visit:
#                 return True
#             visit.add(pos)

#         return False

#     def hash(self, x: int, y: int) -> int:
#         return (x << 32) + y