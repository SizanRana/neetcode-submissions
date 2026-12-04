class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        if len(board) != 9:
            return False
        
        row = {}
        column = {}
        grid = {}

        for i in range(9):
            row[i] = set()
            column[i] = set()
            for j in range(9):
                grid[f"{i//3},{j//3}"] = set()
        
        for i, lists in enumerate(board):
            if len(lists) != 9:
                return False

            for j, item in enumerate(lists):
                if item in row[i]:
                    return False
                elif item != ".":
                    row[i].add(item)

                if item in column[j]:
                    return False
                elif item != ".":
                    column[j].add(item)
                
                if item in grid[f"{i//3},{j//3}"]:
                    return False
                elif item != ".":
                    grid[f"{i//3},{j//3}"].add(item)
    
        return True
                
               
                

                




        