def hanoi_solver(n):
    
    # set up the pegs and string-representation
    peg1 = []
    for disks in range(n,0,-1):
        peg1.append(disks)

    peg2 = []
    peg3 = []
    visual = [f"{peg1} {peg2} {peg3}"]


    def tower_of_hanoi(n, source, destination, auxiliary, moves):
        # Base case:  Move a single disk
        if n == 1:
            destination.append(n)
            source.pop()
            moves.append(f"{peg1} {peg2} {peg3}")
            return 

        # Move n-1 disks from source to auxiliary
        tower_of_hanoi(n - 1, source, auxiliary, destination, moves)

        # Move the largest disk to destination
        destination.append(n)
        source.pop()
        moves.append(f"{peg1} {peg2} {peg3}")

        # Move the n-1 disks from auxiliary to destination
        tower_of_hanoi(n - 1, auxiliary, destination, source, moves)

    # Call the helper function and pass in the pegs
    # print(tower_of_hanoi(n, source , destination , auxiliary, visual))
    puzzle = tower_of_hanoi(n, peg1 , peg3 , peg2, visual)
   
    solution = "\n".join(visual)
    return solution




print("~~~~~~ Three Peg Towers of Hanoi ~~~~~~\n")
n = int(input("How many disks? \n"))

# input validation
    

print(hanoi_solver(n))
