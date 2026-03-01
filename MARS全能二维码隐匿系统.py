import customtkinter as ctk
import qrcode
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers import CircleModuleDrawer
from qrcode.image.styles.colormasks import RadialGradiantColorMask
from PIL import Image, ImageTk, ImageDraw, ImageFont, ImageFilter, ImageEnhance
from tkinter import filedialog, messagebox, colorchooser, Canvas
import io
import os
import random

MANUAL_TEXT = {
    "zh": """MARS 全能二维码隐匿系统 - 软件说明

软件概述：
MARS 全能二维码隐匿系统是一款专业级的本地运行工具，专为二维码的生成、预处理、可视化编辑和深度隐写嵌入而设计，彻底解决多平台引流风控问题。

核心功能：
1. 双列全景控制台：告别繁琐的滚动条，数据源、预处理、隐匿模式、排版引擎四大模块一览无余。
2. 可视化图像处理引擎：内置图片裁剪与拉伸系统。支持上传素材后的自由缩放、长宽比锁定及实时画布预览裁剪。
3. 自适应对比度隐匿（最新技术）：无需显卡和 AI 算力，通过对背景图片的底层像素亮度进行微幅数学偏移，实现人眼视觉上的“完全隐形”，但利用手机摄像头的局部自适应二值化算法依然能秒扫。
4. 动态 GIF 闪现隐写：将二维码封装至常规 GIF 动图中，利用极短帧时差绕过机器审核。
5. 抗机器视觉预处理：集成透视形变、噪点注入、像素膨胀腐蚀等底层算法，专门针对爬虫审核机制进行视觉干扰，同时保障真实用户的扫码成功率。""",
    "en": """MARS Ultimate QR Cloaking System - Software Manual

Overview:
The MARS Ultimate QR Cloaking System is a professional-grade, locally executable tool designed for seamless QR code generation, preprocessing, visual editing, and deep steganographic embedding.

Key Features:
1. Dual-Column Control Center: All parameters are immediately accessible without scrolling.
2. Visual Image Editor: Integrated visual cropping and stretching engine. Supports independent scaling, aspect-ratio locking, and real-time canvas preview.
3. Adaptive Contrast Stealth (Latest Tech): Bypasses standard AI limitations by mathematically altering the luminance of the background image based on the QR matrix. The QR becomes practically invisible to the human eye but remains instantly readable by standard smartphone scanners via local thresholding algorithms.
4. Dynamic GIF Steganography: Embeds QR data within a millisecond flash frame inside a standard GIF payload.
5. Anti-Machine Preprocessing: Includes perspective distortion, noise injection, and morphological transformations to disrupt automated crawler detection while preserving manual scan integrity."""
}

FONT_MAP = {
    "微软雅黑": "msyh.ttc", "黑体": "simhei.ttf", "宋体": "simsun.ttc", "楷体": "simkai.ttf",
    "MS YaHei": "msyh.ttc", "SimHei": "simhei.ttf", "SimSun": "simsun.ttc", "KaiTi": "simkai.ttf"
}

ALIGN_MAP = {
    "左对齐": "left", "居中": "center", "右对齐": "right",
    "Left": "left", "Center": "center", "Right": "right"
}

LANG = {
    "zh": {
        "title": "MARS 全能二维码隐匿系统",
        "btn_lang": "Switch to English",
        "btn_manual": "软件说明",
        "sec_data": "第一部分：数据源定义",
        "url_lbl": "目标链接 (URL):",
        "btn_qr": "上传外部二维码",
        "btn_bg": "上传背景/封面素材",
        "lbl_no_file": "未选择文件",
        "sec_pre": "第二部分：抗审核预处理",
        "pre_0": "0. 无预处理",
        "pre_1": "1. 轻微透视形变",
        "pre_2": "2. 随机噪点注入",
        "pre_3": "3. 边缘高斯模糊",
        "pre_4": "4. 像素膨胀腐蚀",
        "pre_slider": "预处理强度控制:",
        "sec_core": "第三部分：核心伪装引擎",
        "mode_A": "A. 半透明水印融合 (需背景图)",
        "mode_B": "B. 圆点渐变美化 (无需背景图)",
        "mode_C": "C. GIF闪现隐藏 (需封面图)",
        "mode_D": "D. 自适应局部对比度隐匿 (最新极度隐形)",
        "slider_core": "透明度/时长/隐匿强度:",
        "sec_text": "第四部分：图层排版系统",
        "chk_text": "启用文字叠加层",
        "text_content": "文字内容:",
        "text_font": "字体文件:",
        "text_size": "字号:",
        "btn_color": "拾取颜色",
        "lbl_x": "横坐标:",
        "lbl_y": "纵坐标:",
        "btn_gen": "执 行 融 合 生 成",
        "sec_prev": "全景即时预览",
        "btn_save": "导 出 最 终 文 件",
        "crop_title": "MARS 视觉编辑器",
        "crop_keep_ratio": "锁定长宽比例",
        "crop_scale_x": "横向缩放:",
        "crop_scale_y": "纵向缩放:",
        "crop_view_zoom": "视图显示缩放:",
        "crop_apply": "应用裁剪与拉伸",
        "msg_err_bg": "该模式需要先上传背景图片！",
        "msg_success": "文件已成功导出！",
        "msg_err": "处理异常:",
        "manual_title": "MARS 软件说明",
        "fonts": ["微软雅黑", "黑体", "宋体", "楷体"],
        "aligns": ["左对齐", "居中", "右对齐"]
    },
    "en": {
        "title": "MARS Ultimate QR Cloaking System",
        "btn_lang": "切换至中文",
        "btn_manual": "Software Manual",
        "sec_data": "Part 1: Data Source",
        "url_lbl": "Target URL:",
        "btn_qr": "Upload External QR",
        "btn_bg": "Upload Background/Cover",
        "lbl_no_file": "No file selected",
        "sec_pre": "Part 2: Anti-Bot Preprocess",
        "pre_0": "0. None",
        "pre_1": "1. Perspective Warp",
        "pre_2": "2. Noise Injection",
        "pre_3": "3. Gaussian Blur",
        "pre_4": "4. Morphological Transform",
        "pre_slider": "Preprocessing Strength:",
        "sec_core": "Part 3: Core Cloaking Engine",
        "mode_A": "A. Alpha Watermark (needs BG)",
        "mode_B": "B. Dot Gradient Style (no BG)",
        "mode_C": "C. GIF Flash Steganography (needs Cover)",
        "mode_D": "D. Adaptive Contrast Stealth (Latest Tech)",
        "slider_core": "Alpha/Duration/Stealth Intensity:",
        "sec_text": "Part 4: Typography Engine",
        "chk_text": "Enable Text Overlay",
        "text_content": "Text Content:",
        "text_font": "Font File:",
        "text_size": "Size:",
        "btn_color": "Pick Color",
        "lbl_x": "Pos X:",
        "lbl_y": "Pos Y:",
        "btn_gen": "E X E C U T E   E N G I N E",
        "sec_prev": "Live Preview Canvas",
        "btn_save": "E X P O R T   F I L E",
        "crop_title": "MARS Visual Editor",
        "crop_keep_ratio": "Lock Aspect Ratio",
        "crop_scale_x": "Scale X:",
        "crop_scale_y": "Scale Y:",
        "crop_view_zoom": "View Zoom:",
        "crop_apply": "Apply Crop & Stretch",
        "msg_err_bg": "This mode requires a background image!",
        "msg_success": "File exported successfully!",
        "msg_err": "Processing Error:",
        "manual_title": "MARS Software Manual",
        "fonts": ["MS YaHei", "SimHei", "SimSun", "KaiTi"],
        "aligns": ["Left", "Center", "Right"]
    }
}

class ManualWindow(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        self.lang = master.current_lang
        self.title(LANG[self.lang]["manual_title"])
        self.geometry("750x600")
        self.transient(master)
        self.grab_set()

        self.textbox = ctk.CTkTextbox(self, font=(master.sys_font[0], 14), wrap="word")
        self.textbox.pack(fill="both", expand=True, padx=20, pady=20)
        self.textbox.insert("0.0", MANUAL_TEXT[self.lang])
        self.textbox.configure(state="disabled")

class VisualCropEditor(ctk.CTkToplevel):
    def __init__(self, master, pil_image, callback):
        super().__init__(master)
        self.callback = callback
        self.original_img = pil_image.convert("RGBA")
        self.cur_img = self.original_img.copy()
        
        self.lang = master.current_lang
        self.title(LANG[self.lang]["crop_title"])
        self.geometry("1000x750")
        self.transient(master)
        self.grab_set()

        self.ctrl_frame = ctk.CTkFrame(self, height=80)
        self.ctrl_frame.pack(side="top", fill="x", padx=10, pady=10)
        
        self.keep_ratio = ctk.BooleanVar(value=True)
        ctk.CTkCheckBox(self.ctrl_frame, text=LANG[self.lang]["crop_keep_ratio"], variable=self.keep_ratio, command=self.update_canvas).pack(side="left", padx=10)
        
        ctk.CTkLabel(self.ctrl_frame, text=LANG[self.lang]["crop_scale_x"]).pack(side="left", padx=2)
        self.scale_x = ctk.CTkSlider(self.ctrl_frame, from_=0.1, to=3.0, width=100, command=self.on_scale_x)
        self.scale_x.set(1.0)
        self.scale_x.pack(side="left", padx=2)
        
        ctk.CTkLabel(self.ctrl_frame, text=LANG[self.lang]["crop_scale_y"]).pack(side="left", padx=2)
        self.scale_y = ctk.CTkSlider(self.ctrl_frame, from_=0.1, to=3.0, width=100, command=self.on_scale_y)
        self.scale_y.set(1.0)
        self.scale_y.pack(side="left", padx=2)

        ctk.CTkLabel(self.ctrl_frame, text=LANG[self.lang]["crop_view_zoom"], text_color="#4da6ff").pack(side="left", padx=(15, 2))
        self.view_scale = ctk.CTkSlider(self.ctrl_frame, from_=0.05, to=2.0, width=100, command=self.update_canvas, button_color="#4da6ff")
        
        init_scale = min(1.0, 950.0 / self.original_img.width, 600.0 / self.original_img.height)
        self.view_scale.set(init_scale)
        self.view_scale.pack(side="left", padx=2)

        ctk.CTkButton(self.ctrl_frame, text=LANG[self.lang]["crop_apply"], command=self.apply_crop).pack(side="right", padx=10)

        self.canvas = Canvas(self, bg="gray20", cursor="crosshair")
        self.canvas.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        self.rect = None
        self.start_x = None
        self.start_y = None
        self.cur_x = None
        self.cur_y = None

        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)

        self.tk_img = None
        self.img_id = None
        self.update_canvas()

    def on_scale_x(self, val):
        if self.keep_ratio.get():
            self.scale_y.set(val)
        self.update_canvas()

    def on_scale_y(self, val):
        if self.keep_ratio.get():
            self.scale_x.set(val)
        self.update_canvas()

    def update_canvas(self, *args):
        w = int(self.original_img.width * self.scale_x.get())
        h = int(self.original_img.height * self.scale_y.get())
        if w < 10 or h < 10: return
        self.cur_img = self.original_img.resize((w, h), Image.LANCZOS)
        
        vs = self.view_scale.get()
        disp_w, disp_h = int(w * vs), int(h * vs)
        if disp_w < 10 or disp_h < 10: return
        self.disp_img = self.cur_img.resize((disp_w, disp_h), Image.LANCZOS)

        self.tk_img = ImageTk.PhotoImage(self.disp_img)
        self.canvas.delete("all")
        self.img_id = self.canvas.create_image(0, 0, anchor="nw", image=self.tk_img)
        self.rect = None

    def on_press(self, event):
        self.start_x = self.canvas.canvasx(event.x)
        self.start_y = self.canvas.canvasy(event.y)
        if self.rect:
            self.canvas.delete(self.rect)
        self.rect = self.canvas.create_rectangle(self.start_x, self.start_y, self.start_x, self.start_y, outline="red", width=2, dash=(4, 4))

    def on_drag(self, event):
        self.cur_x = self.canvas.canvasx(event.x)
        self.cur_y = self.canvas.canvasy(event.y)
        self.canvas.coords(self.rect, self.start_x, self.start_y, self.cur_x, self.cur_y)

    def on_release(self, event):
        pass

    def apply_crop(self):
        if self.rect:
            coords = self.canvas.coords(self.rect)
            if len(coords) == 4:
                x1, y1, x2, y2 = coords
                x1, x2 = sorted([x1, x2])
                y1, y2 = sorted([y1, y2])
                
                vs = self.view_scale.get()
                x1, y1, x2, y2 = x1/vs, y1/vs, x2/vs, y2/vs
                
                if x2 - x1 > 10 and y2 - y1 > 10:
                    self.cur_img = self.cur_img.crop((int(x1), int(y1), int(x2), int(y2)))
        self.callback(self.cur_img)
        self.destroy()

class MARSQRSystem(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.current_lang = "zh"
        self.sys_font = ("Microsoft YaHei", 13)
        self.sys_font_bold = ("Microsoft YaHei", 15, "bold")
        self.title(LANG[self.current_lang]["title"])
        self.geometry("1400x900")
        
        self.qr_img_data = None
        self.bg_img_data = None
        self.result_img = None
        self.result_gif_frames = None

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=6)
        self.grid_columnconfigure(1, weight=4)

        self.setup_top_bar()
        self.setup_main_layout()
        self.update_ui_text()

    def setup_top_bar(self):
        self.top_frame = ctk.CTkFrame(self, height=40, fg_color="transparent")
        self.top_frame.grid(row=0, column=0, columnspan=2, sticky="ew", padx=20, pady=5)
        self.btn_lang = ctk.CTkButton(self.top_frame, width=150, command=self.toggle_lang)
        self.btn_lang.pack(side="right", padx=(10, 0))
        self.btn_manual = ctk.CTkButton(self.top_frame, width=150, command=self.show_manual, fg_color="#4da6ff")
        self.btn_manual.pack(side="right")

    def show_manual(self):
        ManualWindow(self)

    def setup_main_layout(self):
        self.left_panel = ctk.CTkFrame(self)
        self.left_panel.grid(row=1, column=0, padx=(20, 10), pady=(0, 20), sticky="nsew")
        self.left_panel.grid_rowconfigure(0, weight=1)
        self.left_panel.grid_columnconfigure(0, weight=1)
        self.left_panel.grid_columnconfigure(1, weight=1)

        self.col1 = ctk.CTkFrame(self.left_panel, fg_color="transparent")
        self.col1.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        
        self.lbl_sec_data = ctk.CTkLabel(self.col1, font=self.sys_font_bold, text_color="#4da6ff")
        self.lbl_sec_data.pack(pady=(5, 10), anchor="w")
        
        self.url_var = ctk.StringVar(value="https://mars.io")
        self.url_entry = ctk.CTkEntry(self.col1, textvariable=self.url_var, font=self.sys_font)
        self.url_entry.pack(pady=5, fill="x")
        
        self.btn_qr = ctk.CTkButton(self.col1, font=self.sys_font, command=self.load_qr)
        self.btn_qr.pack(pady=5, fill="x")
        self.lbl_qr = ctk.CTkLabel(self.col1, font=self.sys_font)
        self.lbl_qr.pack(pady=0)

        self.btn_bg = ctk.CTkButton(self.col1, font=self.sys_font, command=self.load_bg)
        self.btn_bg.pack(pady=5, fill="x")
        self.lbl_bg = ctk.CTkLabel(self.col1, font=self.sys_font)
        self.lbl_bg.pack(pady=0)

        self.lbl_sec_pre = ctk.CTkLabel(self.col1, font=self.sys_font_bold, text_color="#4da6ff")
        self.lbl_sec_pre.pack(pady=(25, 10), anchor="w")
        
        self.preprocess_var = ctk.StringVar(value="none")
        self.rb_pre0 = ctk.CTkRadioButton(self.col1, variable=self.preprocess_var, value="none", font=self.sys_font)
        self.rb_pre1 = ctk.CTkRadioButton(self.col1, variable=self.preprocess_var, value="perspective", font=self.sys_font)
        self.rb_pre2 = ctk.CTkRadioButton(self.col1, variable=self.preprocess_var, value="noise", font=self.sys_font)
        self.rb_pre3 = ctk.CTkRadioButton(self.col1, variable=self.preprocess_var, value="blur", font=self.sys_font)
        self.rb_pre4 = ctk.CTkRadioButton(self.col1, variable=self.preprocess_var, value="morph", font=self.sys_font)
        for rb in [self.rb_pre0, self.rb_pre1, self.rb_pre2, self.rb_pre3, self.rb_pre4]:
            rb.pack(pady=6, anchor="w", padx=10)

        self.lbl_pre_slider = ctk.CTkLabel(self.col1, font=self.sys_font)
        self.lbl_pre_slider.pack(pady=(10, 0), anchor="w")
        self.pre_slider = ctk.CTkSlider(self.col1, from_=0.1, to=2.0, number_of_steps=19)
        self.pre_slider.set(1.0)
        self.pre_slider.pack(pady=5, fill="x")

        self.col2 = ctk.CTkFrame(self.left_panel, fg_color="transparent")
        self.col2.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        self.lbl_sec_core = ctk.CTkLabel(self.col2, font=self.sys_font_bold, text_color="#4da6ff")
        self.lbl_sec_core.pack(pady=(5, 10), anchor="w")
        
        self.mode_var = ctk.StringVar(value="stealth")
        self.rb_modA = ctk.CTkRadioButton(self.col2, variable=self.mode_var, value="watermark", font=self.sys_font)
        self.rb_modB = ctk.CTkRadioButton(self.col2, variable=self.mode_var, value="style", font=self.sys_font)
        self.rb_modC = ctk.CTkRadioButton(self.col2, variable=self.mode_var, value="gif", font=self.sys_font)
        self.rb_modD = ctk.CTkRadioButton(self.col2, variable=self.mode_var, value="stealth", font=self.sys_font)
        for rb in [self.rb_modA, self.rb_modB, self.rb_modC, self.rb_modD]:
            rb.pack(pady=6, anchor="w", padx=10)

        self.lbl_slider_core = ctk.CTkLabel(self.col2, font=self.sys_font)
        self.lbl_slider_core.pack(pady=(10, 0), anchor="w")
        self.core_slider = ctk.CTkSlider(self.col2, from_=0.05, to=1.0, number_of_steps=95)
        self.core_slider.set(0.15)
        self.core_slider.pack(pady=5, fill="x")

        self.lbl_sec_text = ctk.CTkLabel(self.col2, font=self.sys_font_bold, text_color="#4da6ff")
        self.lbl_sec_text.pack(pady=(25, 10), anchor="w")
        
        self.text_enable_var = ctk.BooleanVar(value=False)
        self.chk_text = ctk.CTkCheckBox(self.col2, variable=self.text_enable_var, font=self.sys_font)
        self.chk_text.pack(pady=5, anchor="w")

        self.text_content = ctk.StringVar(value="MARS SECURE QR")
        self.text_entry = ctk.CTkEntry(self.col2, textvariable=self.text_content, font=self.sys_font)
        self.text_entry.pack(pady=5, fill="x")

        font_frame = ctk.CTkFrame(self.col2, fg_color="transparent")
        font_frame.pack(fill="x", pady=5)
        self.font_name = ctk.StringVar(value=LANG[self.current_lang]["fonts"][0])
        self.font_menu = ctk.CTkOptionMenu(font_frame, font=self.sys_font, variable=self.font_name, values=LANG[self.current_lang]["fonts"])
        self.font_menu.pack(side="left", expand=True, padx=(0, 5))
        self.text_size = ctk.IntVar(value=40)
        ctk.CTkEntry(font_frame, textvariable=self.text_size, width=50, font=self.sys_font).pack(side="left", padx=5)
        self.text_color = ctk.StringVar(value="#FFFFFF")
        self.btn_color = ctk.CTkButton(font_frame, width=70, command=self.pick_color, fg_color=self.text_color.get())
        self.btn_color.pack(side="left", padx=(5, 0))

        pos_frame = ctk.CTkFrame(self.col2, fg_color="transparent")
        pos_frame.pack(fill="x", pady=5)
        self.lbl_x = ctk.CTkLabel(pos_frame, font=self.sys_font)
        self.lbl_x.pack(side="left")
        self.text_x = ctk.IntVar(value=50)
        ctk.CTkEntry(pos_frame, textvariable=self.text_x, width=50, font=self.sys_font).pack(side="left", padx=(0, 10))
        self.lbl_y = ctk.CTkLabel(pos_frame, font=self.sys_font)
        self.lbl_y.pack(side="left")
        self.text_y = ctk.IntVar(value=50)
        ctk.CTkEntry(pos_frame, textvariable=self.text_y, width=50, font=self.sys_font).pack(side="left", padx=(0, 10))
        self.align_name = ctk.StringVar(value=LANG[self.current_lang]["aligns"][0])
        self.align_menu = ctk.CTkOptionMenu(pos_frame, font=self.sys_font, variable=self.align_name, values=LANG[self.current_lang]["aligns"], width=90)
        self.align_menu.pack(side="left")

        self.btn_generate = ctk.CTkButton(self.col2, font=self.sys_font_bold, height=50, command=self.execute_pipeline, fg_color="#2FA572")
        self.btn_generate.pack(pady=(30, 0), fill="x", side="bottom")

        self.right_panel = ctk.CTkFrame(self)
        self.right_panel.grid(row=1, column=1, padx=(0, 20), pady=(0, 20), sticky="nsew")
        self.lbl_sec_prev = ctk.CTkLabel(self.right_panel, font=self.sys_font_bold)
        self.lbl_sec_prev.pack(pady=10)
        
        self.preview_lbl = ctk.CTkLabel(self.right_panel, text="", width=500, height=500, fg_color="gray15")
        self.preview_lbl.pack(pady=10, expand=True)

        self.btn_save = ctk.CTkButton(self.right_panel, font=self.sys_font_bold, height=50, state="disabled", command=self.save_image)
        self.btn_save.pack(pady=20, padx=40, fill="x")

    def toggle_lang(self):
        old_font = self.font_name.get()
        old_align = self.align_name.get()
        
        try:
            old_font_idx = LANG[self.current_lang]["fonts"].index(old_font)
        except ValueError:
            old_font_idx = 0
            
        try:
            old_align_idx = LANG[self.current_lang]["aligns"].index(old_align)
        except ValueError:
            old_align_idx = 0
            
        self.current_lang = "en" if self.current_lang == "zh" else "zh"
        
        self.font_menu.configure(values=LANG[self.current_lang]["fonts"])
        self.font_name.set(LANG[self.current_lang]["fonts"][old_font_idx])
        
        self.align_menu.configure(values=LANG[self.current_lang]["aligns"])
        self.align_name.set(LANG[self.current_lang]["aligns"][old_align_idx])
        
        self.update_ui_text()

    def update_ui_text(self):
        d = LANG[self.current_lang]
        self.title(d["title"])
        self.btn_lang.configure(text=d["btn_lang"])
        self.btn_manual.configure(text=d["btn_manual"])
        self.lbl_sec_data.configure(text=d["sec_data"])
        self.btn_qr.configure(text=d["btn_qr"])
        self.btn_bg.configure(text=d["btn_bg"])
        
        if self.qr_img_data is None:
            self.lbl_qr.configure(text=d["lbl_no_file"])
        else:
            self.lbl_qr.configure(text="QR Loaded" if self.current_lang == "en" else "已加载外部二维码")
            
        if self.bg_img_data is None:
            self.lbl_bg.configure(text=d["lbl_no_file"])
        else:
            self.lbl_bg.configure(text="BG Loaded" if self.current_lang == "en" else "已加载背景图片")
            
        self.lbl_sec_pre.configure(text=d["sec_pre"])
        self.rb_pre0.configure(text=d["pre_0"])
        self.rb_pre1.configure(text=d["pre_1"])
        self.rb_pre2.configure(text=d["pre_2"])
        self.rb_pre3.configure(text=d["pre_3"])
        self.rb_pre4.configure(text=d["pre_4"])
        self.lbl_pre_slider.configure(text=d["pre_slider"])
        self.lbl_sec_core.configure(text=d["sec_core"])
        self.rb_modA.configure(text=d["mode_A"])
        self.rb_modB.configure(text=d["mode_B"])
        self.rb_modC.configure(text=d["mode_C"])
        self.rb_modD.configure(text=d["mode_D"])
        self.lbl_slider_core.configure(text=d["slider_core"])
        self.lbl_sec_text.configure(text=d["sec_text"])
        self.chk_text.configure(text=d["chk_text"])
        self.btn_color.configure(text=d["btn_color"])
        self.lbl_x.configure(text=d["lbl_x"])
        self.lbl_y.configure(text=d["lbl_y"])
        self.btn_generate.configure(text=d["btn_gen"])
        self.lbl_sec_prev.configure(text=d["sec_prev"])
        self.btn_save.configure(text=d["btn_save"])

    def load_qr(self):
        path = filedialog.askopenfilename(filetypes=[("Images", "*.png *.jpg *.jpeg *.bmp")])
        if path:
            img = Image.open(path)
            VisualCropEditor(self, img, self.set_qr_data)

    def set_qr_data(self, img):
        self.qr_img_data = img
        self.lbl_qr.configure(text="QR Loaded" if self.current_lang == "en" else "已加载外部二维码")

    def load_bg(self):
        path = filedialog.askopenfilename(filetypes=[("Images", "*.png *.jpg *.jpeg *.bmp")])
        if path:
            img = Image.open(path)
            VisualCropEditor(self, img, self.set_bg_data)

    def set_bg_data(self, img):
        self.bg_img_data = img
        self.lbl_bg.configure(text="BG Loaded" if self.current_lang == "en" else "已加载背景图片")

    def pick_color(self):
        color_code = colorchooser.askcolor()[1]
        if color_code:
            self.text_color.set(color_code)
            self.btn_color.configure(fg_color=color_code)

    def generate_base_qr(self, styled=False):
        if self.qr_img_data and not styled:
            return self.qr_img_data.convert("RGBA")
        qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=12, border=2)
        qr.add_data(self.url_var.get())
        qr.make(fit=True)
        if styled:
            return qr.make_image(image_factory=StyledPilImage, module_drawer=CircleModuleDrawer(), color_mask=RadialGradiantColorMask(back_color=(255, 255, 255), center_color=(10, 50, 150), edge_color=(0, 0, 30))).convert("RGBA")
        return qr.make_image(fill_color="black", back_color="white").convert("RGBA")

    def apply_preprocessing(self, img):
        mode = self.preprocess_var.get()
        strength = self.pre_slider.get()
        if mode == "none": return img
        w, h = img.size
        if mode == "perspective":
            shift = int(w * 0.08 * strength)
            coeffs = [1, 0, 0, 0, 1, 0, -shift/w/1000, shift/h/1000]
            img = img.transform((w, h), Image.PERSPECTIVE, coeffs, Image.BICUBIC, fillcolor=(255,255,255,255))
        elif mode == "noise":
            pixels = img.load()
            nl = int(100 * strength)
            for i in range(w):
                for j in range(h):
                    if random.randint(0, 1000) < nl:
                        if pixels[i, j][0] < 128: pixels[i, j] = (random.randint(50,100), random.randint(50,100), random.randint(50,100), 255)
                        else: pixels[i, j] = (random.randint(200,255), random.randint(200,255), random.randint(200,255), 255)
        elif mode == "blur":
            img = img.filter(ImageFilter.GaussianBlur(radius=1.5 * strength))
            img = ImageEnhance.Contrast(img).enhance(1.5)
        elif mode == "morph":
            img = img.filter(ImageFilter.MaxFilter(size=3)) if strength > 1.0 else img.filter(ImageFilter.MinFilter(size=3))
        return img

    def apply_text_overlay(self, img):
        if not self.text_enable_var.get(): return img
        draw = ImageDraw.Draw(img)
        font_file = FONT_MAP.get(self.font_name.get(), "msyh.ttc")
        try: font = ImageFont.truetype(font_file, self.text_size.get())
        except: font = ImageFont.load_default()
        
        text, x, y, color = self.text_content.get(), self.text_x.get(), self.text_y.get(), self.text_color.get()
        align_key = self.align_name.get()
        align = ALIGN_MAP.get(align_key, "left")
        
        bbox = draw.textbbox((0, 0), text, font=font)
        text_w = bbox[2] - bbox[0]
        if align == "center": x -= text_w // 2
        elif align == "right": x -= text_w
        draw.text((x, y), text, font=font, fill=color, align=align)
        return img

    def execute_pipeline(self):
        try:
            core_mode = self.mode_var.get()
            self.result_gif_frames = None
            base_qr = self.generate_base_qr(styled=(core_mode == "style"))
            processed_qr = self.apply_preprocessing(base_qr)

            if core_mode in ["watermark", "gif", "stealth"] and not self.bg_img_data:
                messagebox.showerror("Error" if self.current_lang == "en" else "错误", LANG[self.current_lang]["msg_err_bg"])
                return

            if core_mode == "watermark":
                bg_img = self.bg_img_data.convert("RGBA")
                processed_qr = processed_qr.resize(bg_img.size, Image.LANCZOS)
                qr_data = processed_qr.getdata()
                alpha = int(self.core_slider.get() * 255)
                new_data = [(0, 0, 0, alpha) if item[0] < 128 else (255, 255, 255, 0) for item in qr_data]
                processed_qr.putdata(new_data)
                final_img = Image.alpha_composite(bg_img, processed_qr).convert("RGBA")
                self.result_img = self.apply_text_overlay(final_img).convert("RGB")
                self.update_preview(self.result_img)

            elif core_mode == "style":
                final_img = self.apply_text_overlay(processed_qr.convert("RGBA"))
                self.result_img = final_img.convert("RGB")
                self.update_preview(self.result_img)

            elif core_mode == "gif":
                bg_img = self.bg_img_data.convert("RGBA")
                processed_qr = processed_qr.resize(bg_img.size, Image.LANCZOS).convert("RGBA")
                bg_img = self.apply_text_overlay(bg_img)
                processed_qr = self.apply_text_overlay(processed_qr)
                self.result_gif_frames = [bg_img.convert("RGB"), processed_qr.convert("RGB")]
                self.result_img = self.result_gif_frames[0]
                self.update_preview(self.result_img, is_gif=True)

            elif core_mode == "stealth":
                bg_img = self.bg_img_data.convert("RGB")
                processed_qr = processed_qr.resize(bg_img.size, Image.NEAREST).convert("L")
                intensity = int(self.core_slider.get() * 100) 
                bg_pixels = bg_img.load()
                qr_pixels = processed_qr.load()
                w, h = bg_img.size
                for i in range(w):
                    for j in range(h):
                        r, g, b = bg_pixels[i, j]
                        if qr_pixels[i, j] < 128:
                            bg_pixels[i, j] = (max(0, r - intensity), max(0, g - intensity), max(0, b - intensity))
                        else:
                            bg_pixels[i, j] = (min(255, r + intensity), min(255, g + intensity), min(255, b + intensity))
                final_img = self.apply_text_overlay(bg_img.convert("RGBA"))
                self.result_img = final_img.convert("RGB")
                self.update_preview(self.result_img)

            self.btn_save.configure(state="normal")
        except Exception as e:
            messagebox.showerror("Error" if self.current_lang == "en" else "错误", f'{LANG[self.current_lang]["msg_err"]}\n{str(e)}')

    def update_preview(self, img, is_gif=False):
        preview_img = img.copy()
        preview_img.thumbnail((500, 500), Image.LANCZOS)
        ctk_img = ctk.CTkImage(light_image=preview_img, dark_image=preview_img, size=preview_img.size)
        msg = "[GIF Generated - Export to View]" if self.current_lang == "en" else "[GIF动图生成完毕 - 请点击导出预览]"
        self.preview_lbl.configure(image=ctk_img, text=msg if is_gif else "")

    def save_image(self):
        mode = self.mode_var.get()
        if mode == "gif" and self.result_gif_frames:
            path = filedialog.asksaveasfilename(defaultextension=".gif", filetypes=[("GIF", "*.gif")])
            if path:
                duration_bg = 2500
                duration_qr = int(self.core_slider.get() * 800)
                self.result_gif_frames[0].save(path, save_all=True, append_images=[self.result_gif_frames[1]], duration=[duration_bg, duration_qr], loop=0)
                messagebox.showinfo("Success" if self.current_lang == "en" else "成功", LANG[self.current_lang]["msg_success"])
        elif self.result_img:
            path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg")])
            if path:
                self.result_img.save(path)
                messagebox.showinfo("Success" if self.current_lang == "en" else "成功", LANG[self.current_lang]["msg_success"])

if __name__ == "__main__":
    app = MARSQRSystem()
    app.mainloop()