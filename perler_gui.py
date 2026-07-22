#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import ctypes

if sys.platform == "win32":
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("shushu.perler.v1")

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixel_to_perler import quantize_image, create_perler_pattern, save_color_list

TEXT = {
    "title": "\u9f20\u672f - \u50cf\u7d20\u56fe\u8f6c\u62fc\u8c46\u56fe\u7eb8\u751f\u6210\u5668",
    "original_preview": "\u539f\u56fe\u9884\u89c8",
    "select_image": "\u8bf7\u9009\u62e9\u56fe\u7247\u6587\u4ef6",
    "pattern_preview": "\u56fe\u7eb8\u9884\u89c8",
    "pattern_here": "\u56fe\u7eb8\u5c06\u663e\u793a\u5728\u8fd9\u91cc",
    "control_panel": "\u63a7\u5236\u9762\u677f",
    "btn_select": "\u9009\u62e9\u56fe\u7247",
    "color_algo": "\u989c\u8272\u5339\u914d\u7b97\u6cd5:",
    "btn_generate": "\u751f\u6210\u56fe\u7eb8",
    "btn_save": "\u4fdd\u5b58\u56fe\u7eb8",
    "ready": "\u5c31\u7eea",
    "selected": "\u5df2\u9009\u62e9",
    "error": "\u9519\u8bef",
    "select_fail": "\u9009\u62e9\u5931\u8d25",
    "warning": "\u8b66\u544a",
    "please_select": "\u8bf7\u5148\u9009\u62e9\u56fe\u7247",
    "too_large": "\u56fe\u7247\u5c3a\u5bf8\u8fc7\u5927\uff01",
    "current_size": "\u5f53\u524d\u5c3a\u5bf8",
    "max_allowed": "\u6700\u5927\u5141\u8bb8",
    "size_limit": "\u56fe\u7247\u5c3a\u5bf8\u8d85\u8fc7\u9650\u5236",
    "generating": "\u6b63\u5728\u751f\u6210...",
    "done": "\u5b8c\u6210",
    "colors": "\u79cd\u989c\u8272",
    "beans": "\u9897\u8c46\u5b50",
    "generate_fail": "\u751f\u6210\u5931\u8d25",
    "please_generate": "\u8bf7\u5148\u751f\u6210\u56fe\u7eb8",
    "save_pattern": "\u4fdd\u5b58\u56fe\u7eb8",
    "saved": "\u5df2\u4fdd\u5b58",
    "success": "\u6210\u529f",
    "save_success": "\u4fdd\u5b58\u6210\u529f",
    "save_fail": "\u4fdd\u5b58\u5931\u8d25",
}

class PerlerGUI:

    def __init__(self, root):
        self.root = root
        self.root.title(TEXT["title"])
        self.root.geometry("1000x600")

        icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icon.ico")
        if os.path.exists(icon_path):
            self.root.iconbitmap(icon_path)

        self.input_image = None
        self.pattern_image = None
        self.selected_algorithm = tk.StringVar(value="lab")

        main_frame = ttk.Frame(root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        preview_frame = ttk.Frame(main_frame)
        preview_frame.pack(fill=tk.BOTH, expand=True)

        left_frame = ttk.LabelFrame(preview_frame, text=TEXT["original_preview"], padding="5")
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)

        self.original_label = ttk.Label(left_frame, text=TEXT["select_image"], anchor=tk.CENTER)
        self.original_label.pack(fill=tk.BOTH, expand=True)

        right_frame = ttk.LabelFrame(preview_frame, text=TEXT["pattern_preview"], padding="5")
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5)

        self.pattern_label = ttk.Label(right_frame, text=TEXT["pattern_here"], anchor=tk.CENTER)
        self.pattern_label.pack(fill=tk.BOTH, expand=True)

        control_frame = ttk.LabelFrame(main_frame, text=TEXT["control_panel"], padding="10")
        control_frame.pack(fill=tk.X, pady=10)

        select_btn = ttk.Button(control_frame, text=TEXT["btn_select"], command=self.select_image)
        select_btn.pack(side=tk.LEFT, padx=5)

        algo_frame = ttk.Frame(control_frame)
        algo_frame.pack(side=tk.LEFT, padx=15)

        ttk.Label(algo_frame, text=TEXT["color_algo"]).pack(side=tk.LEFT, padx=5)

        algo_combo = ttk.Combobox(algo_frame, textvariable=self.selected_algorithm, values=["rgb", "lab"], state="readonly", width=10)
        algo_combo.pack(side=tk.LEFT)
        algo_combo.set("lab")

        generate_btn = ttk.Button(control_frame, text=TEXT["btn_generate"], command=self.generate_pattern)
        generate_btn.pack(side=tk.RIGHT, padx=5)

        save_btn = ttk.Button(control_frame, text=TEXT["btn_save"], command=self.save_pattern)
        save_btn.pack(side=tk.RIGHT, padx=5)

        self.status_var = tk.StringVar(value=TEXT["ready"])
        status_bar = ttk.Label(root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(fill=tk.X)

    def select_image(self):
        file_path = filedialog.askopenfilename(title=TEXT["btn_select"], filetypes=[("PNG", "*.png"), ("All", "*.*")])
        if not file_path:
            return
        try:
            self.input_image = Image.open(file_path)
            self.status_var.set("%s: %s %s" % (TEXT["selected"], os.path.basename(file_path), self.input_image.size))
            self.show_image(self.input_image, self.original_label)
            self.pattern_image = None
            self.pattern_label.config(image="")
            self.pattern_label.config(text=TEXT["pattern_here"])
        except Exception as e:
            messagebox.showerror(TEXT["error"], "%s: %s" % (TEXT["error"], e))
            self.status_var.set(TEXT["select_fail"])

    def show_image(self, image, label, is_pixel_art=True):
        preview_width = 400
        preview_height = 400

        iw, ih = image.size
        scale = min(preview_width/iw, preview_height/ih)
        if scale != 1.0:
            resample = Image.NEAREST if is_pixel_art else Image.LANCZOS
            image = image.resize((int(iw*scale), int(ih*scale)), resample)
        if image.mode == "RGBA":
            temp = Image.new("RGB", image.size, (255,255,255))
            temp.paste(image, mask=image.split()[3])
            photo = ImageTk.PhotoImage(temp)
        else:
            photo = ImageTk.PhotoImage(image)
        label.config(image=photo, text="")
        label.image = photo

    def generate_pattern(self):
        if not self.input_image:
            messagebox.showwarning(TEXT["warning"], TEXT["please_select"])
            return

        max_size = 120
        width, height = self.input_image.size
        if width > max_size or height > max_size:
            msg = "%s\n%s: %dx%d\n%s: %dx%d" % (TEXT["too_large"], TEXT["current_size"], width, height, TEXT["max_allowed"], max_size, max_size)
            messagebox.showwarning(TEXT["warning"], msg)
            self.status_var.set(TEXT["size_limit"])
            return

        self.status_var.set(TEXT["generating"])
        self.root.update()
        try:
            algo = self.selected_algorithm.get()
            qimg, cmap, ccount = quantize_image(self.input_image.copy(), algorithm=algo)
            self._last_color_counts = ccount
            self.pattern_image = create_perler_pattern(qimg, cmap)
            self.show_image(self.pattern_image, self.pattern_label, is_pixel_art=False)
            self.status_var.set("%s! %d%s, %d%s" % (TEXT["done"], len(cmap), TEXT["colors"], sum(ccount.values()), TEXT["beans"]))
        except Exception as e:
            messagebox.showerror(TEXT["error"], "%s: %s" % (TEXT["error"], e))
            self.status_var.set(TEXT["generate_fail"])

    def save_pattern(self):
        if not self.pattern_image:
            messagebox.showwarning(TEXT["warning"], TEXT["please_generate"])
            return
        fp = filedialog.asksaveasfilename(title=TEXT["save_pattern"], defaultextension=".png", filetypes=[("PNG", "*.png"), ("All", "*.*")])
        if not fp:
            return
        try:
            self.pattern_image.save(fp)
            base = os.path.splitext(fp)[0]
            if hasattr(self, "_last_color_counts"):
                save_color_list(self._last_color_counts, base + "_colors.txt")
            self.status_var.set("%s: %s" % (TEXT["saved"], os.path.basename(fp)))
            messagebox.showinfo(TEXT["success"], TEXT["save_success"])
        except Exception as e:
            messagebox.showerror(TEXT["error"], "%s: %s" % (TEXT["error"], e))
            self.status_var.set(TEXT["save_fail"])

if __name__ == "__main__":
    root = tk.Tk()
    app = PerlerGUI(root)
    root.mainloop()
