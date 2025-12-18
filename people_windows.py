from ultralytics import YOLO
import cv2
import time
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import os

class PeopleDetection:
    """
    区域入侵检测类
    该类负责检测视频流中的人体目标，并判断是否进入指定的监控区域
    """

    def __init__(self, output_path="output/output_people.mp4"):
        """
        初始化区域入侵检测器
        :param output_path: 输出视频文件路径，默认为"output/output_people.mp4"
        """
        # 设置设备优先使用GPU
        import torch
        device = 'cuda' if torch.cuda.is_available() else 'cpu'
        print(f"区域入侵检测模型将在 {device.upper()} 上运行")
        
        # 加载预训练的YOLO模型
        # 获取当前文件所在目录
        current_dir = os.path.dirname(os.path.abspath(__file__))
        model_path = os.path.join(current_dir, "model", "people.pt")
        self.model = YOLO(model_path)
        self.model.to(device)
        print(f"区域入侵检测模型已加载到 {device.upper()} 上")
        
        # 尝试打开摄像头，如果失败则使用视频文件
        self.cap = cv2.VideoCapture(0)
        
        # 检查摄像头是否成功打开
        if self.cap.isOpened():
            print("信息：未检测到摄像头，将使用预设视频文件")
            # 获取当前文件所在目录
            current_dir = os.path.dirname(os.path.abspath(__file__))
            video_path = os.path.join(current_dir, "videos", "people.mp4")
            self.cap = cv2.VideoCapture(video_path)
            if not self.cap.isOpened():
                print("错误：无法打开视频文件")
                # 创建一个空白帧作为后备方案
                import numpy as np
                blank_frame = np.zeros((480, 640, 3), dtype=np.uint8)
                self.cap = type('MockCap', (), {
                    'read': lambda: (True, blank_frame),
                    'isOpened': lambda: True
                })()
        
        # 获取视频的帧率和分辨率
        self.fps = int(self.cap.get(cv2.CAP_PROP_FPS)) or 30
        self.width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        self.height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        
        # 初始化视频写入器，用于保存处理后的视频
        self.out = None
        self.output_path = output_path
        
        # 帧计数器和开始时间，用于计算FPS
        self.frame_count = 0
        self.start_time = time.time()
        
        # 初始化入侵状态标志
        self.intrusion_detected = False
        
        # 初始化检测区域参数
        self.region_width = 200  # 监控区域宽度
        self.region_height = 200  # 监控区域高度
        self.region_x_offset = 0  # 监控区域相对于中心的X轴偏移量
        self.region_y_offset = 0  # 监控区域相对于中心的Y轴偏移量
        self.is_region_movable = False  # 是否处于可移动状态

    def get_class_color(self, class_id):
        """
        根据类别ID生成随机颜色
        :param class_id: 类别ID
        :return: BGR颜色元组
        """
        np.random.seed(class_id)
        return tuple(np.random.randint(0, 255, 3).tolist())

    def is_in_region(self, x1, y1, x2, y2, region):
        """
        检查目标是否进入监控区域
        :param x1, y1: 目标边界框左上角坐标
        :param x2, y2: 目标边界框右下角坐标
        :param region: 监控区域坐标 (x1, y1, x2, y2)
        :return: 是否进入监控区域
        """
        region_x1, region_y1, region_x2, region_y2 = region
        # 判断目标的边界框是否与监控区域相交
        return not (x2 < region_x1 or x1 > region_x2 or y2 < region_y1 or y1 > region_y2)

    def put_chinese_text(self, img, text, position, font_size, color):
        """
        在图像上绘制中文文本
        :param img: 输入图像
        :param text: 要绘制的文本
        :param position: 文本位置 (x, y)
        :param font_size: 字体大小
        :param color: 文本颜色 (B, G, R)
        :return: 绘制了中文文本的图像
        """
        # 将 OpenCV 图像转换为 Pillow 图像
        pil_img = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
        draw = ImageDraw.Draw(pil_img)
        
        # 使用一个合适的中文字体路径
        try:
            font = ImageFont.truetype("MSYH.TTC", font_size)  # 微软雅黑字体
        except:
            # 如果找不到中文字体，使用默认字体
            font = ImageFont.load_default()
        
        # 绘制文本
        draw.text(position, text, font=font, fill=color)
        
        # 将 Pillow 图像转换回 OpenCV 图像
        return cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)

    def process_frame(self):
        """
        处理单帧图像
        :return: 处理后的图像帧，如果无法读取则返回None
        """
        ret, frame = self.cap.read()
        if not ret:
            return None

        # 获取视频中心点坐标
        center_x, center_y = self.width // 2, self.height // 2

        # 计算监控区域的左上角和右下角坐标，考虑偏移量
        region_x1 = center_x - self.region_width // 2 + self.region_x_offset
        region_y1 = center_y - self.region_height // 2 + self.region_y_offset
        region_x2 = center_x + self.region_width // 2 + self.region_x_offset
        region_y2 = center_y + self.region_height // 2 + self.region_y_offset

        # 使用YOLO模型对当前帧进行目标检测，置信度阈值为0.5
        results = self.model(frame, conf=0.5)

        # 重置入侵状态
        self.intrusion_detected = False

        # 遍历检测到的所有目标
        for result in results[0].boxes:
            # 提取边界框坐标
            box = result.xyxy[0].cpu().numpy().astype(int)
            x1, y1, x2, y2 = box

            # 提取类别和置信度
            class_id = int(result.cls[0])
            confidence = float(result.conf[0])
            class_name = self.model.names[class_id]  # 获取类别名称

            # 如果检测到的是人类目标（类别为'person'），则进行处理
            if class_name == "person":
                # 获取类别颜色
                color = self.get_class_color(class_id)

                # 绘制边界框
                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)

                # 绘制类别和置信度标签
                label = f"{class_name} {confidence:.2f}"
                cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

                # 检查目标是否进入监控区域
                if self.is_in_region(x1, y1, x2, y2, (region_x1, region_y1, region_x2, region_y2)):
                    self.intrusion_detected = True

        # 根据入侵状态绘制监控区域边界和提示信息
        if self.intrusion_detected:
            # 使用Pillow来绘制中文入侵提示
            frame = self.put_chinese_text(frame, "区域入侵!", (10, 50), 40, (0, 0, 255))
            # 绘制红色监控区域边界表示有入侵
            cv2.rectangle(frame, (region_x1, region_y1), (region_x2, region_y2), (0, 0, 255), 2)
        else:
            # 绘制绿色监控区域边界表示无入侵
            cv2.rectangle(frame, (region_x1, region_y1), (region_x2, region_y2), (0, 255, 0), 2)

        # 计算并显示帧率
        self.frame_count += 1
        elapsed_time = time.time() - self.start_time
        fps_display = self.frame_count / elapsed_time
        cv2.putText(frame, f"FPS: {fps_display:.2f}", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

        # 初始化视频写入器（仅在第一次处理帧时）
        if self.out is None:
            # 确保输出目录存在
            os.makedirs(os.path.dirname(self.output_path), exist_ok=True)
            # 创建视频写入器，使用MP4编码格式
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            self.out = cv2.VideoWriter(self.output_path, fourcc, self.fps, (self.width, self.height))
        
        # 写入处理后的帧到输出视频
        if self.out is not None:
            self.out.write(frame)

        return frame

    def __del__(self):
        """
        析构函数，释放资源
        """
        if hasattr(self, 'cap') and self.cap:
            self.cap.release()
        if hasattr(self, 'out') and self.out:
            self.out.release()
            
    def set_region_size(self, width, height):
        """
        设置检测区域大小
        :param width: 区域宽度
        :param height: 区域高度
        """
        self.region_width = width
        self.region_height = height
    
    def set_region_offset(self, x_offset, y_offset):
        """
        设置检测区域偏移
        :param x_offset: X轴偏移量
        :param y_offset: Y轴偏移量
        """
        self.region_x_offset = x_offset
        self.region_y_offset = y_offset
    
    def reset_region(self):
        """
        重置检测区域到默认位置
        """
        self.region_width = 200
        self.region_height = 200
        self.region_x_offset = 0
        self.region_y_offset = 0
    
    def set_region_movable(self, movable):
        """
        启用/禁用区域移动模式
        :param movable: 是否可移动
        """
        self.is_region_movable = movable
        
    def get_region_coordinates(self):
        """
        获取当前区域坐标（用于鼠标交互）
        :return: 区域坐标 (x1, y1, x2, y2)
        """
        center_x, center_y = self.width // 2, self.height // 2
        region_x1 = center_x - self.region_width // 2 + self.region_x_offset
        region_y1 = center_y - self.region_height // 2 + self.region_y_offset
        region_x2 = center_x + self.region_width // 2 + self.region_x_offset
        region_y2 = center_y + self.region_height // 2 + self.region_y_offset
        return region_x1, region_y1, region_x2, region_y2
