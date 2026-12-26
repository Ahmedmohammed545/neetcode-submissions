class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = {i:[] for i in range(9)}
        columns = {i:[] for i in range(9)}
        squares = {}

        for i in range(len(board)):
            for el in board[i]:
                if el == ".":
                    continue
                if el in rows[i]: 
                    return False
                else:
                    rows[i].append(el) 
        
            for j in range(len(board)):
                el = board[i][j]
                if el == ".":
                    continue
                if el in columns[j]:
                    return False
                
                else:
                    columns[j].append(el)
        
        for i in range(len(board)):
            for j in range(len(board)):
                key = (i//3, j//3)
                el = board[i][j]

                if el == ".":
                    continue

                if key not in squares:
                    squares[key] = [el]

                if el in squares[key]:
                    return False

                

            
        
                
                squares[key].append(el)
                
                    
  

        return True 



        