from tkinter import *

# ---- Sudoku Logic ----
def ok(b,r,c,n):
    return all(n!=b[r][i] and n!=b[i][c] for i in range(9)) and \
           all(n!=b[r//3*3+i][c//3*3+j] for i in range(3) for j in range(3))

def solve(b):
    for r in range(9):
        for c in range(9):
            if b[r][c]==0:
                for n in range(1,10):
                    if ok(b,r,c,n):
                        b[r][c]=n
                        if solve(b): return True
                        b[r][c]=0
                return False
    return True

# ---- GUI ----
def run():
    b=[[int(e[r][c].get() or 0) for c in range(9)] for r in range(9)]
    solve(b)
    for r in range(9):
        for c in range(9):
            e[r][c].delete(0,END)
            e[r][c].insert(0,b[r][c])

w=Tk()
w.title("Sudoku Solver")
w.configure(bg="#121212")

e=[[Entry(w,width=2,font=("Consolas",16),bg="#1e1e1e",
          fg="white",insertbackground="white",justify="center")
    for c in range(9)] for r in range(9)]

for r in range(9):
    for c in range(9):
        e[r][c].grid(row=r,column=c,padx=2,pady=2)

Button(w,text="Solve",command=run,bg="#2d2d2d",
       fg="white",font=("Arial",12)).grid(
       row=9,column=0,columnspan=9,pady=10)

w.mainloop()
