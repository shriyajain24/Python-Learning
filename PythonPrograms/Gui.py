import tkinter as tk

root = tk.Tk()
root.title("My GUI Application")
root.geometry("300x400")

frame = tk.Frame(root,bg="lightblue",width=300,height=400)
frame.pack()
tk.Label(frame, text="Welcome to My GUI Application", bg="lightblue", font=("Helvetica", 16)).pack(pady=20)
tk.Entry(frame, width=30).pack(pady=10)
tk.Button(frame, text="Click Me").pack(pady=10)
root.mainloop()