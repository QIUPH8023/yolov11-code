from ultralytics import YOLO
import cv2
import time
import numpy as np
import os

class HatDetection:
    """
    安全帽检测类
    该类负责检测视频流中未佩戴安全帽的人员
    """

    def __init__(self, output_path="output/output_hat.mp4"):
        """
        初始化安全帽检测器
        :param output_path: 输出视频文件路径，默认为"output/output_hat.mp4"
        """
        # 设置设备优先使用GPU
        import torch
        device = 'cuda' if torch.cuda.is_available() else 'cpu'
        print(f"帽子检测模型将在 {device.upper()} 上运行")
        
        # 加载预训练的YOLO模型
        # 获取当前文件所在目录
        current_dir = os.path.dirname(os.path.abspath(__file__))
        model_path = os.path.join(current_dir, "model", "hat.pt")
        self.model = YOLO(model_path)
        self.model.to(device)
        print(f"帽子检测模型已加载到 {device.upper()} 上")
        
        # 尝试打开摄像头，如果失败则使用视频文件
        self.cap = cv2.VideoCapture(0)
        
        # 检查摄像头是否成功打开
        if self.cap.isOpened():
            print("信息：未检测到摄像头，将使用预设视频文件")
            # 获取当前文件所在目录
            current_dir = os.path.dirname(os.path.abspath(__file__))
            video_path = os.path.join(current_dir, "videos", "hat.mp4")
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
        
        # 初始化视频写入器，用于保存处理后的视频
        self.out = None
        self.output_path = output_path
        
        # 获取视频属性：帧率和分辨率
        self.fps = int(self.cap.get(cv2.CAP_PROP_FPS)) or 30
        self.width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        self.height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        
        # 帧计数器和开始时间，用于计算FPS
        self.frame_count = 0
        self.start_time = time.time()

    def get_class_color(self, class_id):
        """
        根据类别ID生成随机颜色
        :param class_id: 类别ID
        :return: BGR颜色元组
        """
        np.random.seed(class_id)
        return tuple(np.random.randint(0, 255, 3).tolist())

    def process_frame(self):
        """
        处理单帧图像
        :return: 处理后的图像帧，如果无法读取则返回None
        """
        ret, frame = self.cap.read()
        if not ret:
            # 如果到达视频末尾，尝试重置到开头
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            ret, frame = self.cap.read()
            if not ret:
                return None

        # 使用YOLO模型对当前帧进行目标检测，置信度阈值为0.5
        results = self.model(frame, conf=0.5)

        # 遍历检测到的所有目标
        for result in results[0].boxes:
            # 提取边界框坐标
            box = result.xyxy[0].cpu().numpy().astype(int)
            x1, y1, x2, y2 = box

            # 提取类别和置信度
            class_id = int(result.cls[0])
            confidence = float(result.conf[0])
            class_name = self.model.names[class_id]  # 获取类别名称

            # 获取类别颜色
            color = self.get_class_color(class_id)

            # 绘制边界框
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)

            # 绘制类别和置信度标签
            label = f"{class_name} {confidence:.2f}"
            cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

            # 如果检测到未戴安全帽的人员，绘制警告信息
            if class_name == "without_helmet":
                # 使用红色绘制警告文本
                cv2.putText(frame, "WARNING: No Helmet Detected!", (10, 70),
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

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
