
import tkinter as tk
import random

def omikuji():
    res = random.choice(["大吉！最高！", "中吉！いいことあるかも", "小吉！まあまあ", "吉！ふつうが一番"])
    lbl.config(text=res)

root = tk.Tk()
root.title("はじめての自作アプリ")
root.geometry("320x200")
root.configure(bg="#222222")

lbl = tk.Label(root, text="ボタンを押してね！", font=("Meiryo", 14, "bold"), bg="#222222", fg="#00ffcc")
lbl.pack(pady=30)

btn = tk.Button(root, text="おみくじを引く", font=("Meiryo", 12), bg="#00ffcc", fg="#000000", command=omikuji)
btn.pack(pady=10)

root.mainloop()
