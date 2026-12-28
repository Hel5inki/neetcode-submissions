class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # ok so immediately i think of using sets
        # having trouble working this one in my brain today
        # the 2D isn't helping on top of moving things from storage today
        # using hint 1 here - tells me what i already think i know
        # using hint 2 here - i already knew that but im still blanking today
        # watched the neetcode solution video through strategy discussion
        # code it on my own after that without looking at his code
        rows, cols, squares = defaultdict(set), defaultdict(set), defaultdict(set)

        for r in range(len(board)):
            for c in range(len(board[0])):
                value = board[r][c]
                if value == '.':
                    continue
                elif value in rows[r]:
                    return False
                elif value in cols[c]:
                    return False
                elif value in squares[(r // 3, c // 3)]:
                    return False
                rows[r].add(value) # had to look up whether set uses add or append method
                cols[c].add(value)
                squares[(r // 3, c // 3)].add(value)

        return True
