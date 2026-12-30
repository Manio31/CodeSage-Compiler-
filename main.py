
import tkinter as tk
from gui.main_window import CodeSageApp


def main():
    root = tk.Tk()
    app = CodeSageApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
