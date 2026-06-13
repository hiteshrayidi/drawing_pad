import tkinter as tk
def start_drawing(event):
    global last_x, last_y
    last_x, last_y = event.x, event.y
def draw(event):
    global last_x, last_y
    canvas.create_line(last_x, last_y, event.x, event.y, fill="black", width=2)
    last_x, last_y = event.x, event.y
root = tk.Tk()
root.title("Mouse Drawing")
canvas = tk.Canvas(root, width=600, height=400, bg="white")
canvas.pack()
canvas.bind("<Button-1>", start_drawing)
canvas.bind("<B1-Motion>", draw)
root.mainloop()