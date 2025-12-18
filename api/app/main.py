import sys
import os
# 将项目根目录添加到Python路径中，以便能够导入项目中的模块
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

# 导入FastAPI相关模块
from fastapi import FastAPI, File, UploadFile, Form
from fastapi.responses import JSONResponse, StreamingResponse
from fastapi.middleware.cors import CORSMiddleware

# 导入OpenCV、NumPy、PIL等图像处理库
import cv2
import numpy as np
from PIL import Image
import io
import base64
import json

# 导入项目中的检测类
from fall_windows import FallDetection
from fire_windows import FireDetection
from hat_windows import HatDetection
from people_windows import PeopleDetection

# 创建FastAPI应用实例
app = FastAPI()

# 添加CORS中间件，允许前端跨域请求
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允许所有来源
    allow_credentials=True,  # 允许携带凭证
    allow_methods=["*"],  # 允许所有HTTP方法
    allow_headers=["*"],  # 允许所有请求头
)

# 全局检测器实例，用于视频流处理
fall_detector = None
fire_detector = None
hat_detector = None
people_detector = None

# 视频流暂停控制变量
stream_paused = {
    "fall": False,
    "fire": False,
    "hat": False,
    "people": False
}

# 视频流停止控制变量
stream_stopped = {
    "fall": False,
    "fire": False,
    "hat": False,
    "people": False
}

def initialize_detectors():
    """
    初始化检测器实例
    确保每个检测器只初始化一次，避免重复创建
    """
    global fall_detector, fire_detector, hat_detector, people_detector
    if fall_detector is None:
        fall_detector = FallDetection()
    if fire_detector is None:
        fire_detector = FireDetection()
    if hat_detector is None:
        hat_detector = HatDetection()
    if people_detector is None:
        people_detector = PeopleDetection()

def process_image_with_detection(image_data, detector_type, region_data=None):
    """
    使用指定类型的检测器处理图像数据
    :param image_data: 图像二进制数据
    :param detector_type: 检测器类型 (fall/fire/hat/people)
    :param region_data: 区域设置数据 (仅用于区域入侵检测)
    :return: 处理后的图像
    """
    # 将图像数据转换为OpenCV格式
    image_array = np.frombuffer(image_data, dtype=np.uint8)
    image = cv2.imdecode(image_array, cv2.IMREAD_COLOR)
    
    # 初始化检测器
    initialize_detectors()
    
    # 根据类型选择对应的检测器
    detector = None
    if detector_type == "fall":
        detector = fall_detector
    elif detector_type == "fire":
        detector = fire_detector
    elif detector_type == "hat":
        detector = hat_detector
    elif detector_type == "people":
        detector = people_detector
        # 处理区域入侵检测的区域设置数据
        if region_data:
            try:
                region_info = json.loads(region_data)
                if "width" in region_info and "height" in region_info:
                    detector.set_region_size(region_info["width"], region_info["height"])
                if "x_offset" in region_info and "y_offset" in region_info:
                    detector.set_region_offset(region_info["x_offset"], region_info["y_offset"])
            except Exception as e:
                print(f"处理区域数据时出错: {e}")
    
    # 使用检测器处理图像
    if detector:
        # 临时替换检测器的视频捕获对象，使其处理提供的图像而不是摄像头/视频
        original_cap = detector.cap
        
        # 创建模拟的视频捕获类，返回提供的图像
        class MockCap:
            def __init__(self, image):
                self.image = image
            def read(self):
                return True, self.image
            def isOpened(self):
                return True
        
        detector.cap = MockCap(image)
        
        # 处理图像
        result_image = detector.process_frame()
        
        # 恢复原始的视频捕获对象
        detector.cap = original_cap
        
        return result_image
    else:
        return image

@app.post("/detect/fall")
async def detect_fall_endpoint(file: UploadFile = File(...)):
    """
    人员倒地检测接口
    :param file: 上传的图像文件
    :return: 处理后的图像
    """
    # 读取上传的图像文件
    image_data = await file.read()
    result_image = process_image_with_detection(image_data, "fall")
    
    # 将处理后的图像转换为字节流返回
    _, buffer = cv2.imencode('.jpg', result_image)
    image_bytes = buffer.tobytes()
    
    return StreamingResponse(io.BytesIO(image_bytes), media_type="image/jpeg")

@app.post("/detect/fire")
async def detect_fire_endpoint(file: UploadFile = File(...)):
    """
    烟火检测接口
    :param file: 上传的图像文件
    :return: 处理后的图像
    """
    # 读取上传的图像文件
    image_data = await file.read()
    result_image = process_image_with_detection(image_data, "fire")
    
    # 将处理后的图像转换为字节流返回
    _, buffer = cv2.imencode('.jpg', result_image)
    image_bytes = buffer.tobytes()
    
    return StreamingResponse(io.BytesIO(image_bytes), media_type="image/jpeg")

@app.post("/detect/hat")
async def detect_hat_endpoint(file: UploadFile = File(...)):
    """
    安全帽检测接口
    :param file: 上传的图像文件
    :return: 处理后的图像
    """
    # 读取上传的图像文件
    image_data = await file.read()
    result_image = process_image_with_detection(image_data, "hat")
    
    # 将处理后的图像转换为字节流返回
    _, buffer = cv2.imencode('.jpg', result_image)
    image_bytes = buffer.tobytes()
    
    return StreamingResponse(io.BytesIO(image_bytes), media_type="image/jpeg")

@app.post("/detect/people")
async def detect_people_endpoint(file: UploadFile = File(...), region: str = Form(None)):
    """
    区域入侵检测接口
    :param file: 上传的图像文件
    :param region: 区域设置参数 (JSON格式字符串)
    :return: 处理后的图像
    """
    # 读取上传的图像文件
    image_data = await file.read()
    result_image = process_image_with_detection(image_data, "people", region)
    
    # 将处理后的图像转换为字节流返回
    _, buffer = cv2.imencode('.jpg', result_image)
    image_bytes = buffer.tobytes()
    
    return StreamingResponse(io.BytesIO(image_bytes), media_type="image/jpeg")

@app.post("/detect/batch")
async def detect_batch_endpoint(
    files: list[UploadFile] = File(...),
    detector_type: str = Form(...)
):
    """
    批量图像检测接口
    :param files: 上传的图像文件列表
    :param detector_type: 检测器类型 (fall/fire/hat/people)
    :return: JSON格式的处理结果，包含每张图片的Base64编码
    """
    results = []
    for file in files:
        # 逐个处理上传的图像文件
        image_data = await file.read()
        result_image = process_image_with_detection(image_data, detector_type)
        
        # 将处理后的图像转换为Base64编码
        _, buffer = cv2.imencode('.jpg', result_image)
        image_base64 = base64.b64encode(buffer).decode('utf-8')
        results.append({
            "filename": file.filename,
            "result": image_base64
        })
    
    return JSONResponse(content={"results": results})

@app.post("/upload/video")
async def upload_video_endpoint(
    detector_type: str = Form(...),
    video_file: UploadFile = File(...)
):
    """
    视频文件上传接口
    :param detector_type: 检测器类型
    :param video_file: 上传的视频文件
    :return: JSON格式的上传结果
    """
    # 处理视频文件上传
    if video_file and video_file.filename:
        # 创建上传目录（如果不存在）
        os.makedirs("uploaded_videos", exist_ok=True)
        video_path = os.path.join("uploaded_videos", video_file.filename)
        
        # 将视频文件写入磁盘
        with open(video_path, "wb") as buffer:
            content = await video_file.read()
            buffer.write(content)
        
        # 检查视频文件是否保存成功
        if os.path.exists(video_path):
            return JSONResponse(content={
                "result": f"视频文件 '{video_file.filename}' 上传成功",
                "video_path": video_path
            })
        else:
            return JSONResponse(content={"result": "保存上传的视频文件失败"}, status_code=500)
    else:
        return JSONResponse(content={"result": "未提供视频文件"}, status_code=400)

@app.post("/configure/stream")
async def configure_stream_endpoint(
    detector_type: str = Form(...),
    stream_source: str = Form("")
):
    """
    视频流配置接口
    :param detector_type: 检测器类型
    :param stream_source: 视频源 (摄像头索引或视频文件路径)
    :return: JSON格式的配置结果
    """
    global fall_detector, fire_detector, hat_detector, people_detector
    
    # 根据检测器类型重新初始化对应的检测器，确保使用新的视频源
    if detector_type == "fall":
        fall_detector = FallDetection(output_path=f"output/output_{detector_type}.mp4")
        if stream_source:
            # 根据stream_source是数字还是路径来决定使用摄像头还是视频文件
            if stream_source.isdigit():
                fall_detector.cap = cv2.VideoCapture(int(stream_source))
            else:
                fall_detector.cap = cv2.VideoCapture(stream_source)
        else:
            # 默认尝试打开摄像头，如果失败则使用默认视频文件
            fall_detector.cap = cv2.VideoCapture(0)
            if not fall_detector.cap.isOpened():
                current_dir = os.path.dirname(os.path.abspath(__file__))
                video_path = os.path.join(current_dir, "..", "videos", "fall.mp4")
                fall_detector.cap = cv2.VideoCapture(video_path)
        detector = fall_detector
    elif detector_type == "fire":
        fire_detector = FireDetection(output_path=f"output/output_{detector_type}.mp4")
        if stream_source:
            if stream_source.isdigit():
                fire_detector.cap = cv2.VideoCapture(int(stream_source))
            else:
                fire_detector.cap = cv2.VideoCapture(stream_source)
        else:
            fire_detector.cap = cv2.VideoCapture(0)
            if not fire_detector.cap.isOpened():
                current_dir = os.path.dirname(os.path.abspath(__file__))
                video_path = os.path.join(current_dir, "..", "videos", "fire.mp4")
                fire_detector.cap = cv2.VideoCapture(video_path)
        detector = fire_detector
    elif detector_type == "hat":
        hat_detector = HatDetection(output_path=f"output/output_{detector_type}.mp4")
        if stream_source:
            if stream_source.isdigit():
                hat_detector.cap = cv2.VideoCapture(int(stream_source))
            else:
                hat_detector.cap = cv2.VideoCapture(stream_source)
        else:
            hat_detector.cap = cv2.VideoCapture(0)
            if not hat_detector.cap.isOpened():
                current_dir = os.path.dirname(os.path.abspath(__file__))
                video_path = os.path.join(current_dir, "..", "videos", "hat.mp4")
                hat_detector.cap = cv2.VideoCapture(video_path)
        detector = hat_detector
    elif detector_type == "people":
        people_detector = PeopleDetection(output_path=f"output/output_{detector_type}.mp4")
        if stream_source:
            if stream_source.isdigit():
                people_detector.cap = cv2.VideoCapture(int(stream_source))
            else:
                people_detector.cap = cv2.VideoCapture(stream_source)
        else:
            people_detector.cap = cv2.VideoCapture(0)
            if not people_detector.cap.isOpened():
                current_dir = os.path.dirname(os.path.abspath(__file__))
                video_path = os.path.join(current_dir, "..", "videos", "people.mp4")
                people_detector.cap = cv2.VideoCapture(video_path)
        detector = people_detector
    else:
        return JSONResponse(content={"result": "无效的检测器类型"}, status_code=400)
    
    # 验证视频捕获对象是否初始化成功
    if not detector.cap.isOpened():
        return JSONResponse(content={"result": "无法打开视频源"}, status_code=500)
    
    return JSONResponse(content={"result": f"{detector_type} 视频流配置成功"})

@app.post("/set-region")
async def set_region_endpoint(
    detector_type: str = Form(...),
    width: int = Form(...),
    height: int = Form(...),
    x_offset: int = Form(0),
    y_offset: int = Form(0)
):
    """
    设置区域入侵检测区域接口
    :param detector_type: 检测器类型 (必须为people)
    :param width: 区域宽度
    :param height: 区域高度
    :param x_offset: X轴偏移量
    :param y_offset: Y轴偏移量
    :return: JSON格式的设置结果
    """
    # 初始化检测器
    initialize_detectors()
    
    # 只支持区域入侵检测的区域设置
    if detector_type == "people":
        people_detector.set_region_size(width, height)
        people_detector.set_region_offset(x_offset, y_offset)
        return JSONResponse(content={
            "result": "区域设置成功",
            "region": {
                "width": width,
                "height": height,
                "x_offset": x_offset,
                "y_offset": y_offset
            }
        })
    else:
        return JSONResponse(content={"result": "区域设置仅支持区域入侵检测"}, status_code=400)

@app.post("/update-region-position")
async def update_region_position_endpoint(
    detector_type: str = Form(...),
    x_offset: int = Form(0),
    y_offset: int = Form(0)
):
    """
    更新区域入侵检测区域位置接口
    :param detector_type: 检测器类型 (必须为people)
    :param x_offset: X轴偏移量
    :param y_offset: Y轴偏移量
    :return: JSON格式的更新结果
    """
    # 初始化检测器
    initialize_detectors()
    
    # 只支持区域入侵检测的区域位置更新
    if detector_type == "people":
        people_detector.set_region_offset(x_offset, y_offset)
        return JSONResponse(content={
            "result": "区域位置更新成功",
            "region": {
                "x_offset": x_offset,
                "y_offset": y_offset
            }
        })
    else:
        return JSONResponse(content={"result": "区域位置更新仅支持区域入侵检测"}, status_code=400)

def generate_frames(detector_type):
    """
    生成视频流帧数据
    :param detector_type: 检测器类型
    :yield: 视频帧数据
    """
    global stream_paused, stream_stopped
    # 初始化检测器
    initialize_detectors()
    
    # 根据类型选择对应的检测器
    detector = None
    if detector_type == "fall":
        detector = fall_detector
    elif detector_type == "fire":
        detector = fire_detector
    elif detector_type == "hat":
        detector = hat_detector
    elif detector_type == "people":
        detector = people_detector
    
    if detector:
        while True:
            # 检查视频流是否已停止
            if stream_stopped.get(detector_type, False):
                # 重置停止标志
                stream_stopped[detector_type] = False
                break
                
            # 检查视频流是否已暂停
            if stream_paused.get(detector_type, False):
                # 短暂休眠以避免忙等待
                import time
                time.sleep(0.1)
                continue
                
            # 处理视频帧
            frame = detector.process_frame()
            if frame is None:
                break
                
            # 将帧编码为JPEG格式
            _, buffer = cv2.imencode('.jpg', frame)
            frame_bytes = buffer.tobytes()
            
            # 以multipart格式产出帧数据
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@app.post("/pause-stream")
async def pause_stream_endpoint(detector_type: str = Form(...)):
    """
    暂停视频流接口
    :param detector_type: 检测器类型
    :return: JSON格式的操作结果
    """
    global stream_paused
    if detector_type in stream_paused:
        stream_paused[detector_type] = True
        return JSONResponse(content={"result": f"{detector_type} 视频流已暂停"})
    else:
        return JSONResponse(content={"result": "无效的检测器类型"}, status_code=400)

@app.post("/resume-stream")
async def resume_stream_endpoint(detector_type: str = Form(...)):
    """
    恢复视频流接口
    :param detector_type: 检测器类型
    :return: JSON格式的操作结果
    """
    global stream_paused
    if detector_type in stream_paused:
        stream_paused[detector_type] = False
        return JSONResponse(content={"result": f"{detector_type} 视频流已恢复"})
    else:
        return JSONResponse(content={"result": "无效的检测器类型"}, status_code=400)

@app.post("/stop-stream")
async def stop_stream_endpoint(detector_type: str = Form(...)):
    """
    停止视频流接口
    :param detector_type: 检测器类型
    :return: JSON格式的操作结果
    """
    global stream_stopped, stream_paused
    if detector_type in stream_stopped.keys():
        # 标记视频流已停止
        stream_stopped[detector_type] = True
        # 如果已暂停则取消暂停
        stream_paused[detector_type] = False
        return JSONResponse(content={"result": f"{detector_type} 视频流已停止"})
    else:
        return JSONResponse(content={"result": "无效的检测器类型"}, status_code=400)

@app.get("/stream/{detector_type}")
def video_feed(detector_type: str):
    """
    视频流获取接口
    :param detector_type: 检测器类型
    :return: 视频流数据
    """
    return StreamingResponse(generate_frames(detector_type), media_type='multipart/x-mixed-replace; boundary=frame')

if __name__ == "__main__":
    # 程序入口点，启动Uvicorn服务器
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
