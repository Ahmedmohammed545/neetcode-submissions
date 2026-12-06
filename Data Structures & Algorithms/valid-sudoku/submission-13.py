class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = {i:[] for i in range(9)}
        columns = {i:[] for i in range(9)}
        squares = {}


        for i in range(len(board)):
            for j in range(len(board)):
                
                el = board[i][j]
                if el == ".":
                    continue

                if el in rows[i]:
                    return False

                rows[i].append(el)

                if el in columns[j]:
                    return False

                columns[j].append(el) 

                key = (i//3, j//3) 
                
                if key not in squares:
                    squares[key] = []

                if el in squares[key]:
                    return False

                squares[key].append(el)

        return True
                
                

