# 智能检测API接口详细设计文档

## 概述

本API提供了四种智能检测功能：
1. 人员倒地检测 (Fall Detection)
2. 烟火检测 (Fire Detection)
3. 安全帽检测 (Hat Detection)
4. 区域入侵检测 (People/Zone Intrusion Detection)

API采用RESTful设计风格，支持图片上传检测、批量图片检测、视频流配置等功能。

## 基础配置

### 启动API服务

```bash
# 进入api目录
cd api

# 安装依赖
pip install -r requirements.txt

# 启动API服务
python app/main.py
```

API服务默认运行在 `http://localhost:8000`

## API接口详解

### 1. 单张图片检测

#### 1.1 人员倒地检测

**接口地址**: `POST /detect/fall`

**请求参数**:
- `file`: 图片文件 (multipart/form-data)

**响应**: 处理后的图片 (JPEG格式)

**示例代码 (Python)**:
```python
import requests

url = "http://localhost:8000/detect/fall"
files = {"file": open("test_image.jpg", "rb")}

response = requests.post(url, files=files)
with open("fall_result.jpg", "wb") as f:
    f.write(response.content)
```

**API代码实现说明**:
```python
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
```

#### 1.2 烟火检测

**接口地址**: `POST /detect/fire`

**请求参数**:
- `file`: 图片文件 (multipart/form-data)

**响应**: 处理后的图片 (JPEG格式)

**示例代码 (Python)**:
```python
import requests

url = "http://localhost:8000/detect/fire"
files = {"file": open("fire_image.jpg", "rb")}

response = requests.post(url, files=files)
with open("fire_result.jpg", "wb") as f:
    f.write(response.content)
```

**API代码实现说明**:
```python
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
```

#### 1.3 安全帽检测

**接口地址**: `POST /detect/hat`

**请求参数**:
- `file`: 图片文件 (multipart/form-data)

**响应**: 处理后的图片 (JPEG格式)

**示例代码 (Python)**:
```python
import requests

url = "http://localhost:8000/detect/hat"
files = {"file": open("worker_image.jpg", "rb")}

response = requests.post(url, files=files)
with open("hat_result.jpg", "wb") as f:
    f.write(response.content)
```

**API代码实现说明**:
```python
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
```

#### 1.4 区域入侵检测

**接口地址**: `POST /detect/people`

**请求参数**:
- `file`: 图片文件 (multipart/form-data)
- `region`: 区域设置 (可选，JSON格式字符串)
  - `width`: 区域宽度 (默认200)
  - `height`: 区域高度 (默认200)
  - `x_offset`: X轴偏移量 (默认0)
  - `y_offset`: Y轴偏移量 (默认0)

**响应**: 处理后的图片 (JPEG格式)

**示例代码 (Python)**:
```python
import requests
import json

url = "http://localhost:8000/detect/people"
files = {"file": open("people_image.jpg", "rb")}
data = {"region": json.dumps({
    "width": 300,
    "height": 300,
    "x_offset": 50,
    "y_offset": -30
})}

response = requests.post(url, files=files, data=data)
with open("people_result.jpg", "wb") as f:
    f.write(response.content)
```

**API代码实现说明**:
```python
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
```

### 2. 批量图片检测

**接口地址**: `POST /detect/batch`

**请求参数**:
- `files`: 图片文件数组 (multipart/form-data)
- `detector_type`: 检测器类型 (fall|fire|hat|people)

**响应**: JSON格式
```json
{
  "results": [
    {
      "filename": "image1.jpg",
      "result": "base64_encoded_image_data"
    },
    {
      "filename": "image2.jpg", 
      "result": "base64_encoded_image_data"
    }
  ]
}
```

**示例代码 (Python)**:
```python
import requests
import base64

url = "http://localhost:8000/detect/batch"
files = [
    ("files", open("image1.jpg", "rb")),
    ("files", open("image2.jpg", "rb"))
]
data = {"detector_type": "people"}

response = requests.post(url, files=files, data=data)
results = response.json()["results"]

for result in results:
    filename = result["filename"]
    image_data = base64.b64decode(result["result"])
    with open(f"batch_{filename}", "wb") as f:
        f.write(image_data)
```

**API代码实现说明**:
```python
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
```

### 3. 视频文件上传

**接口地址**: `POST /upload/video`

**请求参数**:
- `detector_type`: 检测器类型 (fall|fire|hat|people)
- `video_file`: 视频文件 (multipart/form-data)

**响应**: JSON格式
```json
{
  "result": "Video file 'test.mp4' uploaded successfully",
  "video_path": "uploaded_videos/test.mp4"
}
```

**示例代码 (Python)**:
```python
import requests

url = "http://localhost:8000/upload/video"
files = {"video_file": open("test_video.mp4", "rb")}
data = {"detector_type": "fall"}

response = requests.post(url, files=files, data=data)
result = response.json()
print(result["result"])
print("视频保存路径:", result["video_path"])
```

**API代码实现说明**:
```python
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
```

### 4. 视频流配置

**接口地址**: `POST /configure/stream`

**请求参数**:
- `detector_type`: 检测器类型 (fall|fire|hat|people)
- `stream_source`: 视频源 (摄像头索引或视频文件路径，可选)

**响应**: JSON格式
```json
{
  "result": "fall stream configured successfully"
}
```

**示例代码 (Python)**:
```python
import requests

url = "http://localhost:8000/configure/stream"
data = {
    "detector_type": "fire",
    "stream_source": "0"  # 使用摄像头0
}

response = requests.post(url, data=data)
result = response.json()
print(result["result"])
```

**API代码实现说明**:
```python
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
```

### 5. 区域入侵检测区域设置

**接口地址**: `POST /set-region`

**请求参数**:
- `detector_type`: 检测器类型 (必须为people)
- `width`: 区域宽度
- `height`: 区域高度
- `x_offset`: X轴偏移量 (可选，默认0)
- `y_offset`: Y轴偏移量 (可选，默认0)

**响应**: JSON格式
```json
{
  "result": "Region set successfully",
  "region": {
    "width": 250,
    "height": 250,
    "x_offset": 20,
    "y_offset": -10
  }
}
```

**示例代码 (Python)**:
```python
import requests

url = "http://localhost:8000/set-region"
data = {
    "detector_type": "people",
    "width": 300,
    "height": 300,
    "x_offset": 50,
    "y_offset": -30
}

response = requests.post(url, data=data)
result = response.json()
print("区域设置结果:", result["result"])
print("区域信息:", result["region"])
```

**API代码实现说明**:
```python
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
```

### 6. 视频流控制

#### 6.1 暂停视频流

**接口地址**: `POST /pause-stream`

**请求参数**:
- `detector_type`: 检测器类型 (fall|fire|hat|people)

**响应**: JSON格式
```json
{
  "result": "fall stream paused"
}
```

**API代码实现说明**:
```python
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
```

#### 6.2 恢复视频流

**接口地址**: `POST /resume-stream`

**请求参数**:
- `detector_type`: 检测器类型 (fall|fire|hat|people)

**响应**: JSON格式
```json
{
  "result": "fall stream resumed"
}
```

**API代码实现说明**:
```python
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
```

#### 6.3 停止视频流

**接口地址**: `POST /stop-stream`

**请求参数**:
- `detector_type`: 检测器类型 (fall|fire|hat|people)

**响应**: JSON格式
```json
{
  "result": "fall stream stopped"
}
```

**API代码实现说明**:
```python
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
```

**示例代码 (Python)**:
```python
import requests

# 暂停视频流
pause_url = "http://localhost:8000/pause-stream"
pause_data = {"detector_type": "people"}
pause_response = requests.post(pause_url, data=pause_data)
print(pause_response.json()["result"])

# 恢复视频流
resume_url = "http://localhost:8000/resume-stream"
resume_data = {"detector_type": "people"}
resume_response = requests.post(resume_url, data=resume_data)
print(resume_response.json()["result"])

# 停止视频流
stop_url = "http://localhost:8000/stop-stream"
stop_data = {"detector_type": "people"}
stop_response = requests.post(stop_url, data=stop_data)
print(stop_response.json()["result"])
```

### 7. 视频流获取

**接口地址**: `GET /stream/{detector_type}`

**路径参数**:
- `detector_type`: 检测器类型 (fall|fire|hat|people)

**响应**: 视频流 (multipart/x-mixed-replace)

**示例代码 (Python)**:
```python
import requests

url = "http://localhost:8000/stream/people"
response = requests.get(url, stream=True)

# 处理视频流数据
for chunk in response.iter_content(chunk_size=1024):
    if chunk:
        # 处理视频帧数据
        pass
```

**API代码实现说明**:
```python
@app.get("/stream/{detector_type}")
def video_feed(detector_type: str):
    """
    视频流获取接口
    :param detector_type: 检测器类型
    :return: 视频流数据
    """
    return StreamingResponse(generate_frames(detector_type), media_type='multipart/x-mixed-replace; boundary=frame')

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
```

## 错误处理

所有接口在出错时会返回适当的HTTP状态码和错误信息：

- `400`: 请求参数错误
- `404`: 接口不存在
- `500`: 服务器内部错误

错误响应格式:
```json
{
  "detail": "错误描述信息"
}
```

## 使用示例

### 完整的检测流程示例

```python
import requests
import json

# 1. 上传视频文件
upload_url = "http://localhost:8000/upload/video"
files = {"video_file": open("test_video.mp4", "rb")}
data = {"detector_type": "people"}
upload_response = requests.post(upload_url, files=files, data=data)
video_path = upload_response.json()["video_path"]

# 2. 配置视频流
config_url = "http://localhost:8000/configure/stream"
config_data = {
    "detector_type": "people",
    "stream_source": video_path
}
config_response = requests.post(config_url, data=config_data)

# 3. 设置检测区域
region_url = "http://localhost:8000/set-region"
region_data = {
    "detector_type": "people",
    "width": 300,
    "height": 300,
    "x_offset": 50,
    "y_offset": -30
}
region_response = requests.post(region_url, data=region_data)

# 4. 获取视频流
stream_url = "http://localhost:8000/stream/people"
# 可以在浏览器中打开此URL查看视频流
print(f"视频流地址: {stream_url}")
```

## 注意事项

1. 确保API服务已启动并正常运行
2. 上传的文件大小不应超过服务器限制
3. 视频流接口需要持续连接，适合在浏览器中直接访问
4. 批量检测时，建议控制文件数量避免超时
5. 区域设置仅对区域入侵检测有效
6. 所有接口均支持跨域请求(CORS)
