import tkinter as tk
from tkinter import ttk

# 创建主窗口
root = tk.Tk()
root.title("Slug Dungeon")

# 设置窗口大小
root.geometry("800x600")

# 1. 左侧：游戏地图区域
canvas = tk.Canvas(root, width=400, height=400, bg='beige')
canvas.grid(row=0, column=0, padx=10, pady=10)

# 绘制网格
grid_size = 50  # 每个方格的大小
rows, cols = 8, 8  # 网格的行数和列数
for i in range(rows):
    for j in range(cols):
        x1, y1 = j * grid_size, i * grid_size
        x2, y2 = x1 + grid_size, y1 + grid_size
        canvas.create_rectangle(x1, y1, x2, y2, outline="black", width=2)

# 这里可以绘制游戏角色或者其他物体
canvas.create_oval(50, 50, 100, 100, fill="blue")  # Player
canvas.create_text(75, 75, text="Player", fill="white")
canvas.create_oval(200, 50, 250, 100, fill="green")  # Slug
canvas.create_text(225, 75, text="Angry Slug", fill="white")

# 2. 右侧：实体状态表格区域
info_frame = tk.Frame(root)
info_frame.grid(row=0, column=1, padx=10, pady=10, sticky="n")

# 表格标题
headers = ["Name", "Position", "Weapon", "Health", "Poison"]
for col, header in enumerate(headers):
    lbl = tk.Label(info_frame, text=header, font=("Arial", 12, "bold"))
    lbl.grid(row=0, column=col, padx=5, pady=5)

# 示例数据
entities = [
    ["AngrySlug", "(1, 4)", "PoisonSword", "5", "0"],
    ["NiceSlug", "(4, 5)", "HealingRock", "10", "0"],
    ["ScaredSlug", "(6, 6)", "PoisonDart", "3", "0"]
]

# 添加实体数据
for row, entity in enumerate(entities, start=1):
    for col, value in enumerate(entity):
        lbl = tk.Label(info_frame, text=value, font=("Arial", 10))
        lbl.grid(row=row, column=col, padx=5, pady=5)

# 3. 底部：按钮区域
bottom_frame = tk.Frame(root)
bottom_frame.grid(row=1, column=0, columnspan=2, pady=10)

# 玩家状态
player_info_headers = ["Name", "Position", "Weapon", "Health", "Poison"]
player_info = ["Player", "(4, 2)", "None", "30", "0"]
for col, header in enumerate(player_info_headers):
    lbl = tk.Label(bottom_frame, text=header, font=("Arial", 12, "bold"))
    lbl.grid(row=0, column=col, padx=5, pady=5)

for col, value in enumerate(player_info):
    lbl = tk.Label(bottom_frame, text=value, font=("Arial", 10))
    lbl.grid(row=1, column=col, padx=5, pady=5)

# 按钮
load_button = tk.Button(bottom_frame, text="Load Game", font=("Arial", 12))
load_button.grid(row=2, column=0, columnspan=2, pady=10)

quit_button = tk.Button(bottom_frame, text="Quit", font=("Arial", 12), command=root.quit)
quit_button.grid(row=2, column=2, columnspan=2, pady=10)

# 启动主循环
root.mainloop()