import tkinter as tk
from tkinter import messagebox

class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🧩 Sudoku Solver")
        self.entries = [[None for _ in range(9)] for _ in range(9)]
        self.build_grid()
        self.add_buttons()

    def build_grid(self):
        for row in range(9):
            for col in range(9):
                entry = tk.Entry(self.root, width=2, font=('Arial', 18), justify='center', borderwidth=1, relief='solid')
                entry.grid(row=row, column=col, padx=2, pady=2)
                self.entries[row][col] = entry

    def add_buttons(self):
        solve_btn = tk.Button(self.root, text="Solve", command=self.solve, font=('Arial', 14), bg="lightgreen")
        solve_btn.grid(row=9, column=0, columnspan=4, sticky='we', pady=10)

        clear_btn = tk.Button(self.root, text="Clear", command=self.clear_grid, font=('Arial', 14), bg="lightcoral")
        clear_btn.grid(row=9, column=5, columnspan=4, sticky='we', pady=10)

    def get_grid(self):
        grid = []
        for row in range(9):
            current_row = []
            for col in range(9):
                val = self.entries[row][col].get()
                if val == "":
                    current_row.append(0)
                elif val.isdigit() and 1 <= int(val) <= 9:
                    current_row.append(int(val))
                else:
                    messagebox.showerror("Invalid Input", f"Invalid entry at ({row+1},{col+1}). Enter digits 1-9.")
                    return None
            grid.append(current_row)
        return grid

    def set_grid(self, grid):
        for row in range(9):
            for col in range(9):
                self.entries[row][col].delete(0, tk.END)
                if grid[row][col] != 0:
                    self.entries[row][col].insert(0, str(grid[row][col]))

    def clear_grid(self):
        for row in range(9):
            for col in range(9):
                self.entries[row][col].delete(0, tk.END)

    def solve(self):
        grid = self.get_grid()
        if grid and self.solve_sudoku(grid):
            self.set_grid(grid)
        elif grid:
            messagebox.showinfo("Sudoku Solver", "No solution exists.")

    def find_empty(self, grid):
        for i in range(9):
            for j in range(9):
                if grid[i][j] == 0:
                    return i, j
        return None

    def is_valid(self, grid, num, pos):
        row, col = pos

        if any(grid[row][i] == num for i in range(9)):
            return False

        if any(grid[i][col] == num for i in range(9)):
            return False

        box_x = col // 3
        box_y = row // 3
        for i in range(box_y * 3, box_y * 3 + 3):
            for j in range(box_x * 3, box_x * 3 + 3):
                if grid[i][j] == num:
                    return False

        return True

    def solve_sudoku(self, grid):
        empty = self.find_empty(grid)
        if not empty:
            return True
        row, col = empty

        for num in range(1, 10):
            if self.is_valid(grid, num, (row, col)):
                grid[row][col] = num
                if self.solve_sudoku(grid):
                    return True
                grid[row][col] = 0  # backtrack

        return False

# Run the app
root = tk.Tk()
app = SudokuGUI(root)
root.mainloop()
