#python programs to print a star pattern based on the number of rows specified by the user
# get the number of rows from user

n = int(input("Enter the number of rows: "))

#outer loop for each row
for i in range(1, n+1):
    #inner loop for each coloumn in the row
    for j in range(i):
        print('*', end=" ")
        #print star, end with space instead of new line
           
        #After each row, print a new line
    print()