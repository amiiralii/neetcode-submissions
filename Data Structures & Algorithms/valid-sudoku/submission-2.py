class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def col_extractor(board):
            for i in range(len(board)):
                yield [row[i] for row in board]
        
        def sq_extractor(board):
            for i in range(0, len(board), 3):
                sq = []
                for row in board[i:i+3]:
                    sq.append(row[i])
                    sq.append(row[i+1])
                    sq.append(row[i+2])
                print(i, sq)
                yield sq

        digits = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
        for d in digits:
            for row in board:
                if row.count(d) > 1:
                    return False
            for col in col_extractor(board):
                if col.count(d) > 1:
                    return False
            for sq in sq_extractor(board):
                if sq.count(d) > 1:
                    return False
        return True