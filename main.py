
import tkinter as tk

from interface.dashboard import Dashboard


def main():

    window = tk.Tk()

    app = Dashboard(window)

    window.mainloop()


if __name__ == "__main__":

    main()
