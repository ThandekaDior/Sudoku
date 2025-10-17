import sys

with open (sys.argv[1],'r') as file:
    puzzleraw = file.readlines()  

puzzle = [list(map(int,line.split())) for line in puzzleraw]

for lst in puzzle:
      print(lst)
print('')

rows=puzzle.copy()
cols=(len(puzzle[0]))
column=[]
for cols_index in range (cols):
    columns=[row[cols_index]for row in puzzle]
    column.append (columns)


sub_grid=[]
cell_1=[rows[i][:3]for i in range(3)]
cell_2=[rows[i][3:6]for i in range(3)]
cell_3=[rows[i][6:9]for i in range(3)]


cell_4=[rows[i+3][:3]for i in range(3)]
cell_5=[rows[i+3][3:6]for i in range(3)]
cell_6=[rows[i+3][6:9]for i in range(3)]


cell_7=[rows[i+6][:3]for i in range(3)]
cell_8=[rows[i+6][3:6]for i in range(3)]
cell_9=[rows[i+6][6:9]for i in range(3)]


def solve_possible(puzzle,rows,column,num):
    #checking if similar number in row
    for i in rows:
        if puzzle[rows][i]==num:
            return False
        
    for i in range(9):
        if puzzle[i][column]==num:
            return False
        
def empty_space(puzzle):
    #replace empty space with 1-9
    temp_list=[]
    for i,rows in enumerate(puzzle):
        for j,num in enumerate(rows):
            if num == 0:
                print("Index",[i,j],"\n")

def find_cell(puzzle):
    for i in sub_grid in enumerate(puzzle):
        for j,num in enumerate(sub_grid):
            if num==0:
                return("Cells",[i,j])
                
                
def numbers(puzzle,rows,column):
    #check validity in all directions(rows,columns & cells) and appending to list
    numbers=[]
    for num in range(1,10):
        if numbers(puzzle,rows,column):
            numbers.append(num)
    return numbers

def solve_possible(puzzle, row, column, num):
    #using range, checking for the possibility of substitution / solving
    if num in puzzle[row]:
        return False
    
    for i in range(9):
        if puzzle[i][column] == num:
            return False
    
    start_row = (row // 3) * 3
    start_col = (column // 3) * 3
    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if puzzle[i][j] == num:
                return False
    
    return True


def fill_empty_spaces(puzzle):
    for x in range(5):
        for i in range(9):
            for j in range(9):
                    if puzzle[i][j] == 0: 

                        valid_numbers = []
                        for num in range(1, 10):  
                            if solve_possible(puzzle, i, j, num):
                                valid_numbers.append(num)
                        
                        
                        if len(valid_numbers) == 1:
                            puzzle[i][j] = valid_numbers[0]
                            print(f"Filled cell at ({i}, {j}) with {valid_numbers[0]}")
                        elif len(valid_numbers) > 1:
                            print(f"Multiple valid numbers for cell ({i}, {j}): {valid_numbers}")
                        else:
                            print(f"No valid numbers for cell ({i}, {j})")
    return x

fill_empty_spaces(puzzle)

print("\nUpdated Puzzle:")
for lst in puzzle:
    print(lst)

thing = open('solved_puzzle.txt', 'w')
for lst in puzzle:
    thing.write(str(lst))
    thing.write('\n')
thing.close()
