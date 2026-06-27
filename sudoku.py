from collections import deque

squares=[(r,c) for r in range(9) for c in range(9)]
peers={}

for r,c in squares:
    box_r,box_c=3*(r//3),3*(c//3)
    neighbors=neighbors=neighbors=(
    {(r,i) for i in range(9)}| 
    {(i,c) for i in range(9)}| 
    {(box_r+i,box_c+j) for i in range(3) for j in range(3)}
)
    neighbors.remove((r,c))
    peers[(r,c)]=neighbors


def revise(domains,xi,xj):
    revised=False
    for x in domains[xi].copy():
        if all(x==y for y in domains[xj]):
            domains[xi].remove(x)
            revised=True
    return revised

def ac3(domains,initial_queue=None):
    if initial_queue is None:
        queue=deque([(xi,xj) for xi in squares for xj in peers[xi]])
    else:
        queue=deque(initial_queue)
    
    while queue:
        xi,xj=queue.popleft() 
        if revise(domains,xi,xj):
            if not domains[xi]: 
                return False
            for xk in peers[xi]-{xj}:
                queue.append((xk,xi))
    return True

def backtrack(domains):
    if all(len(domains[s])==1 for s in squares): 
        return domains
    unassigned=[s for s in squares if len(domains[s])>1]
    var=min(unassigned, key=lambda s: len(domains[s]))
    
    for val in domains[var]:
        new_domains={s: domains[s].copy() for s in squares}
        new_domains[var]={val}
        
        if ac3(new_domains,[(xk,var) for xk in peers[var]]):
            result=backtrack(new_domains)
            if result: 
                return result      
    return False


def solve_sudoku(grid_str):
    domains={s: set(range(1, 10)) for s in squares}
    
    for i,val in enumerate(grid_str):
        if val!="0":
            domains[squares[i]] = {int(val)}
            
    if ac3(domains):
        return backtrack(domains)
    return None

def print_grid(domains):
    for r in range(9):
        row_vals = [str(list(domains[(r,c)])[0]) for c in range(9)]
        print(" ".join(row_vals[:3])+" | "+" ".join(row_vals[3:6])+" | "+" ".join(row_vals[6:]))
        if r in (2,5): 
            print("-"*21)


if __name__=='__main__':
    print("SUDOKU SOLVER (AC-3)")
    print("Enter your Sudoku puzzle row by row")
    print("Use 0 for empty spaces (eg. 530070000)")
    print("Type q to exit\n")

    while True:
        grid_string = ""
        abort=False
        for r in range(1,10):
            row_input=input(f"Row {r}: ").strip().replace(" ","")
            if row_input.lower() in ['q','quit','exit']:
                abort=True
                break
                
            while len(row_input)!=9:
                print("Error: You must enter exactly 9 characters for the row")
                row_input=input(f"Row{r}: ").strip().replace(" ","")
                if row_input.lower() in ['q','quit','exit']:
                    abort=True
                    break
                    
            if abort:break
            grid_string+=row_input
            
        if abort:
            print("Exiting.")
            break
            
        
        solution=solve_sudoku(grid_string)
        
        if solution:
            print("Solution:")
            print_grid(solution)
            print()
        else:
            print("No solution exists for this puzzle.\n")
