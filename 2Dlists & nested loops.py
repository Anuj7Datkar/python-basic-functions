#2D lists and nested loops

num_grid = [
    [1, 2, 3], 
    [4, 5, 6], 
    [7, 8, 9],
    [0] 
]

print(num_grid[1][1])   #printing single num using[rows][columns]

for row in num_grid:    #printing 2d lists using nested loops
    for col in row :
        print(col)    