class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        hSet = set()
        vSet = set()
        bSet = set()
        s = 0
        k = 0
        for i in range(9):
            h = 0
            for j in range(9):
                if board[i][j] != ".":
                    if board[i][j] in hSet:
                        return False
                    hSet.add(board[i][j])
                if board[j][i] != ".":    
                    if board[j][i] in vSet:
                        return False
                    vSet.add(board[j][i])
                
            hSet.clear()
            vSet.clear()


            for h in range(s,s+3):
                for c in range(k,k+3):
                    if board[h][c] != ".":
                        if board[h][c] in bSet:
                            return False
                        bSet.add(board[h][c])
            bSet.clear()
            s += 3
            if (i+1)%3==0:
                s = 0
                k +=3
        return True 