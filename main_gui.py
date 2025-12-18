import tkinter as tk
from tkinter import ttk
import cv2
from PIL import Image, ImageTk
import numpy as np
from fall_windows import FallDetection
from fire_windows import FireDetection
from hat_windows import HatDetection
from people_windows import PeopleDetection

class DetectionGUI:
    """
    安全检测系统图形用户界面类
    提供四个检测功能的图形界面：人员倒地检测、烟火检测、安全帽检测、区域入侵检测
    """

    def __init__(self, root):
        """
        初始化图形用户界面
        :param root: Tkinter根窗口
        """
        self.root = root
        self.root.title("安全检测系统")
        
        # 设置初始窗口大小
        self.root.geometry("1280x720")
        
        # 创建标签页控件
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(pady=10, expand=True, fill='both')
        
        # 创建四个标签页面
        self.fall_frame = ttk.Frame(self.notebook)
        self.fire_frame = ttk.Frame(self.notebook)
        self.hat_frame = ttk.Frame(self.notebook)
        self.people_frame = ttk.Frame(self.notebook)
        
        # 将页面添加到notebook
        self.notebook.add(self.fall_frame, text="人员倒地检测")
        self.notebook.add(self.fire_frame, text="烟火检测")
        self.notebook.add(self.hat_frame, text="安全帽检测")
        self.notebook.add(self.people_frame, text="区域入侵")
        
        # 初始化四个检测器
        self.fall_detector = FallDetection()
        self.fire_detector = FireDetection()
        self.hat_detector = HatDetection()
        self.people_detector = PeopleDetection()
        
        # 设置各个页面的视频显示和控制按钮
        self.setup_fall_page()
        self.setup_fire_page()
        self.setup_hat_page()
        self.setup_people_page()
        
        # 视频状态标志，用于跟踪各个检测器是否正在运行
        self.is_fall_running = False
        self.is_fire_running = False
        self.is_hat_running = False
        self.is_people_running = False
        
        # 创建黑色背景图像，用于初始化显示
        self.create_black_background()
        
        # 绑定窗口大小改变事件，以便动态调整显示
        self.root.bind('<Configure>', self.on_window_resize)

    def create_black_background(self):
        """
        创建黑色背景图像
        """
        # 创建黑色背景图像
        self.black_background = np.zeros((480, 640, 3), dtype=np.uint8)
        self.display_black_background()

    def display_black_background(self):
        """
        在所有视频标签上显示黑色背景
        """
        # 将numpy数组转换为PIL图像，再转换为Tkinter PhotoImage
        black_img = Image.fromarray(self.black_background)
        black_photo = ImageTk.PhotoImage(image=black_img)
        
        # 在所有标签页上显示黑色背景
        self.fall_video_label.configure(image=black_photo)
        self.fall_video_label.image = black_photo
        
        self.fire_video_label.configure(image=black_photo)
        self.fire_video_label.image = black_photo
        
        self.hat_video_label.configure(image=black_photo)
        self.hat_video_label.image = black_photo
        
        self.people_video_label.configure(image=black_photo)
        self.people_video_label.image = black_photo

    def on_window_resize(self, event):
        """
        窗口大小改变事件处理函数
        :param event: 窗口大小改变事件
        """
        # 获取当前窗口大小，确保最小值
        window_width = max(self.root.winfo_width(), 100)
        window_height = max(self.root.winfo_height(), 100)
        
        # 更新黑色背景尺寸，确保不会出现负数
        bg_height = max(window_height-100, 100)
        bg_width = max(window_width-50, 100)
        self.black_background = np.zeros((bg_height, bg_width, 3), dtype=np.uint8)
        
        # 如果没有运行任何检测，则更新黑色背景显示
        if not (self.is_fall_running or self.is_fire_running or self.is_hat_running or self.is_people_running):
            self.display_black_background()

    def setup_fall_page(self):
        """
        设置人员倒地检测页面
        """
        # 视频显示区域
        self.fall_video_label = tk.Label(self.fall_frame)
        self.fall_video_label.pack(pady=10, expand=True, fill='both')
        
        # 创建右键菜单
        self.fall_context_menu = tk.Menu(self.fall_frame, tearoff=0)
        self.fall_context_menu.add_command(label="暂停", command=self.pause_fall_detection)
        self.fall_context_menu.add_command(label="继续", command=self.resume_fall_detection)
        
        # 绑定右键点击事件
        self.fall_video_label.bind("<Button-3>", self.show_fall_context_menu)
        
        # 控制按钮
        self.fall_start_btn = tk.Button(self.fall_frame, text="启动检测", command=self.toggle_fall_detection)
        self.fall_start_btn.pack(pady=5)

    def setup_fire_page(self):
        """
        设置烟火检测页面
        """
        self.fire_video_label = tk.Label(self.fire_frame)
        self.fire_video_label.pack(pady=10, expand=True, fill='both')
        
        # 创建右键菜单
        self.fire_context_menu = tk.Menu(self.fire_frame, tearoff=0)
        self.fire_context_menu.add_command(label="暂停", command=self.pause_fire_detection)
        self.fire_context_menu.add_command(label="继续", command=self.resume_fire_detection)
        
        # 绑定右键点击事件
        self.fire_video_label.bind("<Button-3>", self.show_fire_context_menu)
        
        self.fire_start_btn = tk.Button(self.fire_frame, text="启动检测", command=self.toggle_fire_detection)
        self.fire_start_btn.pack(pady=5)

    def setup_hat_page(self):
        """
        设置安全帽检测页面
        """
        self.hat_video_label = tk.Label(self.hat_frame)
        self.hat_video_label.pack(pady=10, expand=True, fill='both')
        
        # 创建右键菜单
        self.hat_context_menu = tk.Menu(self.hat_frame, tearoff=0)
        self.hat_context_menu.add_command(label="暂停", command=self.pause_hat_detection)
        self.hat_context_menu.add_command(label="继续", command=self.resume_hat_detection)
        
        # 绑定右键点击事件
        self.hat_video_label.bind("<Button-3>", self.show_hat_context_menu)
        
        self.hat_start_btn = tk.Button(self.hat_frame, text="启动检测", command=self.toggle_hat_detection)
        self.hat_start_btn.pack(pady=5)

    def setup_people_page(self):
        """
        设置区域入侵检测页面
        """
        self.people_video_label = tk.Label(self.people_frame)
        self.people_video_label.pack(pady=10, expand=True, fill='both')
        
        # 创建右键菜单
        self.people_context_menu = tk.Menu(self.people_frame, tearoff=0)
        self.people_context_menu.add_command(label="暂停", command=self.pause_people_detection)
        self.people_context_menu.add_command(label="继续", command=self.resume_people_detection)
        
        # 绑定右键点击事件
        self.people_video_label.bind("<Button-3>", self.show_people_context_menu)
        
        # 绑定鼠标事件用于拖拽区域
        self.people_video_label.bind("<Button-1>", self.on_mouse_click)
        self.people_video_label.bind("<B1-Motion>", self.on_mouse_drag)
        self.people_video_label.bind("<ButtonRelease-1>", self.on_mouse_release)
        
        # 控制按钮框架
        self.people_control_frame = tk.Frame(self.people_frame)
        self.people_control_frame.pack(pady=5)
        
        self.people_start_btn = tk.Button(self.people_control_frame, text="启动检测", command=self.toggle_people_detection)
        self.people_start_btn.pack(side=tk.LEFT, padx=5)
        
        # 移动区域按钮
        self.edit_region_btn = tk.Button(self.people_control_frame, text="移动区域", command=self.toggle_region_editing)
        self.edit_region_btn.pack(side=tk.LEFT, padx=5)
        
        # 区域大小输入框架
        self.region_size_frame = tk.Frame(self.people_control_frame)
        self.region_size_frame.pack(side=tk.LEFT, padx=5)
        
        tk.Label(self.region_size_frame, text="宽度:").pack(side=tk.LEFT)
        self.region_width_var = tk.StringVar(value="200")
        self.region_width_entry = tk.Entry(self.region_size_frame, textvariable=self.region_width_var, width=5)
        self.region_width_entry.pack(side=tk.LEFT, padx=2)
        
        tk.Label(self.region_size_frame, text="高度:").pack(side=tk.LEFT)
        self.region_height_var = tk.StringVar(value="200")
        self.region_height_entry = tk.Entry(self.region_size_frame, textvariable=self.region_height_var, width=5)
        self.region_height_entry.pack(side=tk.LEFT, padx=2)
        
        # 应用按钮
        self.apply_region_btn = tk.Button(self.people_control_frame, text="应用", command=self.apply_region_settings)
        self.apply_region_btn.pack(side=tk.LEFT, padx=5)
        
        # 重置区域按钮
        self.reset_region_btn = tk.Button(self.people_control_frame, text="重置检测区域", command=self.reset_detection_region)
        self.reset_region_btn.pack(side=tk.LEFT, padx=5)
        
        # 初始化编辑状态和鼠标拖拽相关变量
        self.is_editing_region = False
        self.drag_start_x = 0
        self.drag_start_y = 0
        self.original_offset_x = 0
        self.original_offset_y = 0

    def update_video(self, frame, video_label):
        """
        更新视频显示
        :param frame: 要显示的视频帧
        :param video_label: 用于显示视频的标签
        """
        if frame is not None:
            # 获取当前窗口大小
            window_width = self.root.winfo_width()
            window_height = self.root.winfo_height()
            
            # 调整图像大小以适应窗口
            frame = cv2.resize(frame, (window_width-50, window_height-100))
            
            # 转换图像格式用于显示 (BGR转RGB)
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frame = Image.fromarray(frame)
            frame = ImageTk.PhotoImage(image=frame)
            video_label.configure(image=frame)
            video_label.image = frame

    def toggle_fall_detection(self):
        """
        切换人员倒地检测的启动/停止状态
        """
        if not self.is_fall_running:
            self.is_fall_running = True
            self.fall_start_btn.configure(text="停止检测")
            self.process_fall_video()
        else:
            self.is_fall_running = False
            # 停止时，重置到初始状态并重新创建检测器
            self.fall_start_btn.configure(text="启动检测")
            self.fall_detector = FallDetection()
            self.display_black_background()

    def toggle_fire_detection(self):
        """
        切换烟火检测的启动/停止状态
        """
        if not self.is_fire_running:
            self.is_fire_running = True
            self.fire_start_btn.configure(text="停止检测")
            self.process_fire_video()
        else:
            self.is_fire_running = False
            # 停止时，重置到初始状态并重新创建检测器
            self.fire_start_btn.configure(text="启动检测")
            self.fire_detector = FireDetection()
            self.display_black_background()

    def toggle_hat_detection(self):
        """
        切换安全帽检测的启动/停止状态
        """
        if not self.is_hat_running:
            self.is_hat_running = True
            self.hat_start_btn.configure(text="停止检测")
            self.process_hat_video()
        else:
            self.is_hat_running = False
            # 停止时，重置到初始状态并重新创建检测器
            self.hat_start_btn.configure(text="启动检测")
            self.hat_detector = HatDetection()
            self.display_black_background()

    def toggle_people_detection(self):
        """
        切换区域入侵检测的启动/停止状态
        """
        if not self.is_people_running:
            self.is_people_running = True
            self.people_start_btn.configure(text="停止检测")
            self.process_people_video()
        else:
            self.is_people_running = False
            # 停止时，重置到初始状态并重新创建检测器
            self.people_start_btn.configure(text="启动检测")
            self.people_detector = PeopleDetection()
            self.display_black_background()

    def process_fall_video(self):
        """
        处理人员倒地检测视频流
        """
        if self.is_fall_running:
            frame = self.fall_detector.process_frame()
            self.update_video(frame, self.fall_video_label)
            # 每10毫秒处理一帧
            self.root.after(10, self.process_fall_video)

    def process_fire_video(self):
        """
        处理烟火检测视频流
        """
        if self.is_fire_running:
            frame = self.fire_detector.process_frame()
            self.update_video(frame, self.fire_video_label)
            # 每10毫秒处理一帧
            self.root.after(10, self.process_fire_video)

    def process_hat_video(self):
        """
        处理安全帽检测视频流
        """
        if self.is_hat_running:
            frame = self.hat_detector.process_frame()
            self.update_video(frame, self.hat_video_label)
            # 每10毫秒处理一帧
            self.root.after(10, self.process_hat_video)

    def process_people_video(self):
        """
        处理区域入侵检测视频流
        """
        if self.is_people_running:
            frame = self.people_detector.process_frame()
            self.update_video(frame, self.people_video_label)
            # 每10毫秒处理一帧
            self.root.after(10, self.process_people_video)

    # 显示右键菜单的函数
    def show_fall_context_menu(self, event):
        """
        显示人员倒地检测的右键菜单
        :param event: 鼠标事件
        """
        try:
            self.fall_context_menu.tk_popup(event.x_root, event.y_root)
        finally:
            self.fall_context_menu.grab_release()

    def show_fire_context_menu(self, event):
        """
        显示烟火检测的右键菜单
        :param event: 鼠标事件
        """
        try:
            self.fire_context_menu.tk_popup(event.x_root, event.y_root)
        finally:
            self.fire_context_menu.grab_release()

    def show_hat_context_menu(self, event):
        """
        显示安全帽检测的右键菜单
        :param event: 鼠标事件
        """
        try:
            self.hat_context_menu.tk_popup(event.x_root, event.y_root)
        finally:
            self.hat_context_menu.grab_release()

    def show_people_context_menu(self, event):
        """
        显示区域入侵检测的右键菜单
        :param event: 鼠标事件
        """
        try:
            self.people_context_menu.tk_popup(event.x_root, event.y_root)
        finally:
            self.people_context_menu.grab_release()

    # 暂停和继续检测的函数
    def pause_fall_detection(self):
        """
        暂停人员倒地检测
        """
        if self.is_fall_running:
            self.is_fall_running = False
            self.fall_start_btn.configure(text="继续检测")

    def resume_fall_detection(self):
        """
        继续人员倒地检测
        """
        if not self.is_fall_running:
            self.is_fall_running = True
            self.fall_start_btn.configure(text="停止检测")
            self.process_fall_video()

    def pause_fire_detection(self):
        """
        暂停烟火检测
        """
        if self.is_fire_running:
            self.is_fire_running = False
            self.fire_start_btn.configure(text="继续检测")

    def resume_fire_detection(self):
        """
        继续烟火检测
        """
        if not self.is_fire_running:
            self.is_fire_running = True
            self.fire_start_btn.configure(text="停止检测")
            self.process_fire_video()

    def pause_hat_detection(self):
        """
        暂停安全帽检测
        """
        if self.is_hat_running:
            self.is_hat_running = False
            self.hat_start_btn.configure(text="继续检测")

    def resume_hat_detection(self):
        """
        继续安全帽检测
        """
        if not self.is_hat_running:
            self.is_hat_running = True
            self.hat_start_btn.configure(text="停止检测")
            self.process_hat_video()

    def pause_people_detection(self):
        """
        暂停区域入侵检测
        """
        if self.is_people_running:
            self.is_people_running = False
            self.people_start_btn.configure(text="继续检测")

    def resume_people_detection(self):
        """
        继续区域入侵检测
        """
        if not self.is_people_running:
            self.is_people_running = True
            self.people_start_btn.configure(text="停止检测")
            self.process_people_video()
            
    # 切换区域编辑模式
    def toggle_region_editing(self):
        """
        切换区域编辑模式
        """
        self.is_editing_region = not self.is_editing_region
        if self.is_editing_region:
            self.edit_region_btn.configure(text="完成编辑")
            # 启用区域移动模式
            self.people_detector.set_region_movable(True)
        else:
            self.edit_region_btn.configure(text="移动区域")
            # 禁用区域移动模式
            self.people_detector.set_region_movable(False)
    
    # 应用区域设置
    def apply_region_settings(self):
        """
        应用区域设置
        """
        try:
            width = int(self.region_width_var.get())
            height = int(self.region_height_var.get())
            # 设置新的区域大小
            self.people_detector.set_region_size(width, height)
        except ValueError:
            # 如果输入无效，保持原值
            pass
    
    # 重置检测区域
    def reset_detection_region(self):
        """
        重置检测区域到默认值
        """
        # 重置区域到默认值
        self.people_detector.reset_region()
        # 更新输入框显示
        self.region_width_var.set("200")
        self.region_height_var.set("200")
        # 如果正在编辑，退出编辑模式
        if self.is_editing_region:
            self.is_editing_region = False
            self.edit_region_btn.configure(text="移动区域")
            self.people_detector.set_region_movable(False)
            
    # 鼠标点击事件处理
    def on_mouse_click(self, event):
        """
        鼠标点击事件处理
        :param event: 鼠标事件
        """
        if self.is_editing_region and self.is_people_running:
            # 记录鼠标点击的起始位置
            self.drag_start_x = event.x
            self.drag_start_y = event.y
            
            # 记录当前的区域偏移量
            self.original_offset_x = self.people_detector.region_x_offset
            self.original_offset_y = self.people_detector.region_y_offset
    
    # 鼠标拖拽事件处理
    def on_mouse_drag(self, event):
        """
        鼠标拖拽事件处理
        :param event: 鼠标事件
        """
        if self.is_editing_region and self.is_people_running:
            # 计算鼠标移动的距离
            dx = event.x - self.drag_start_x
            dy = event.y - self.drag_start_y
            
            # 更新区域偏移量
            new_offset_x = self.original_offset_x + dx
            new_offset_y = self.original_offset_y + dy
            
            # 设置新的区域偏移量
            self.people_detector.set_region_offset(new_offset_x, new_offset_y)
    
    # 鼠标释放事件处理
    def on_mouse_release(self, event):
        """
        鼠标释放事件处理
        :param event: 鼠标事件
        """
        # 鼠标释放时不需要特殊处理
        pass

if __name__ == "__main__":
    # 程序入口点
    root = tk.Tk()
    app = DetectionGUI(root)
    root.mainloop()
