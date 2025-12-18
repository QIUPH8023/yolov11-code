# 智能检测API服务

## 概述

本API服务基于先进的计算机视觉技术和深度学习模型，提供了四种智能检测功能：
1. 人员倒地检测 - 用于检测场景中是否有人员倒地的情况
2. 烟火检测 - 用于检测火灾或烟雾情况
3. 安全帽检测 - 用于检测工作人员是否佩戴安全帽
4. 区域入侵检测 - 用于检测是否有人进入指定监控区域

## 功能特点

- 🎥 **视频流配置** - 支持配置摄像头或视频文件作为检测源
- 📁 **视频文件上传** - 支持上传视频文件进行检测
- 🖼️ **单张图片上传检测** - 支持单张图片的实时检测
- 📦 **批量图片上传检测** - 支持多张图片的批量检测
- 🎯 **区域入侵检测区域自定义** - 可自定义监控区域的大小和位置
- 🔧 **视频流控制** - 支持暂停、恢复和停止视频流
- 🌐 **跨域支持** - 支持前端跨域请求

## API端点详解

### 1. 单张图片检测

#### 人员倒地检测
检测图片中是否存在倒地的人员
```
POST /detect/fall
Content-Type: multipart/form-data

参数:
file: [图片文件] - 要检测的图片文件

响应:
处理后的图片(JPEG格式)，标记出检测到的目标
```

#### 烟火检测
检测图片中是否存在火灾或烟雾
```
POST /detect/fire
Content-Type: multipart/form-data

参数:
file: [图片文件] - 要检测的图片文件

响应:
处理后的图片(JPEG格式)，标记出检测到的烟火目标
```

#### 安全帽检测
检测图片中的工作人员是否佩戴安全帽
```
POST /detect/hat
Content-Type: multipart/form-data

参数:
file: [图片文件] - 要检测的图片文件

响应:
处理后的图片(JPEG格式)，标记出未佩戴安全帽的人员
```

#### 区域入侵检测
检测图片中是否有人进入指定监控区域
```
POST /detect/people
Content-Type: multipart/form-data

参数:
file: [图片文件] - 要检测的图片文件
region: {"width": 200, "height": 200, "x_offset": 0, "y_offset": 0} (可选) - 监控区域设置

响应:
处理后的图片(JPEG格式)，标记出入侵区域和入侵人员
```

### 2. 批量图片检测
同时检测多张图片，适用于需要批量处理的场景
```
POST /detect/batch
Content-Type: multipart/form-data

参数:
files: [图片文件数组] - 要检测的图片文件列表
detector_type: fall|fire|hat|people - 检测器类型

响应:
JSON格式结果，包含每张图片的Base64编码处理结果
{
  "results": [
    {
      "filename": "image1.jpg",
      "result": "base64_encoded_image_data"
    },
    ...
  ]
}
```

### 3. 视频文件上传
上传视频文件用于后续的视频流检测
```
POST /upload/video
Content-Type: multipart/form-data

参数:
detector_type: fall|fire|hat|people - 检测器类型
video_file: [视频文件] - 要上传的视频文件

响应:
JSON格式结果
{
  "result": "视频文件 'test.mp4' 上传成功",
  "video_path": "uploaded_videos/test.mp4"
}
```

### 4. 视频流配置
配置视频源（摄像头或视频文件）用于实时检测
```
POST /configure/stream
Content-Type: application/x-www-form-urlencoded

参数:
detector_type: fall|fire|hat|people - 检测器类型
stream_source: [摄像头索引或视频文件路径] - 视频源，默认为摄像头0

响应:
JSON格式结果
{
  "result": "fall 视频流配置成功"
}
```

### 5. 区域入侵检测区域设置
设置区域入侵检测的监控区域大小和位置
```
POST /set-region
Content-Type: application/x-www-form-urlencoded

参数:
detector_type: people - 检测器类型（仅支持区域入侵检测）
width: [区域宽度] - 监控区域宽度
height: [区域高度] - 监控区域高度
x_offset: [X轴偏移] (可选，默认0) - 监控区域X轴偏移量
y_offset: [Y轴偏移] (可选，默认0) - 监控区域Y轴偏移量

响应:
JSON格式结果
{
  "result": "区域设置成功",
  "region": {
    "width": 200,
    "height": 200,
    "x_offset": 0,
    "y_offset": 0
  }
}
```

### 6. 视频流控制

#### 暂停视频流
暂停指定检测器的视频流处理
```
POST /pause-stream
Content-Type: application/x-www-form-urlencoded

参数:
detector_type: fall|fire|hat|people - 检测器类型

响应:
JSON格式结果
{
  "result": "fall 视频流已暂停"
}
```

#### 恢复视频流
恢复指定检测器的视频流处理
```
POST /resume-stream
Content-Type: application/x-www-form-urlencoded

参数:
detector_type: fall|fire|hat|people - 检测器类型

响应:
JSON格式结果
{
  "result": "fall 视频流已恢复"
}
```

#### 停止视频流
停止指定检测器的视频流处理
```
POST /stop-stream
Content-Type: application/x-www-form-urlencoded

参数:
detector_type: fall|fire|hat|people - 检测器类型

响应:
JSON格式结果
{
  "result": "fall 视频流已停止"
}
```

### 7. 视频流获取
获取指定检测器的实时视频流
```
GET /stream/{detector_type}

路径参数:
detector_type: fall|fire|hat|people - 检测器类型

响应:
视频流 (multipart/x-mixed-replace)
```

## 快速开始

### 1. 安装依赖
```bash
# 进入api目录
cd api

# 安装所需依赖包
pip install -r requirements.txt
```

### 2. 运行API服务
```bash
# 方法一：直接运行Python文件
python api/app/main.py

# 方法二：使用批处理文件（Windows）
start_api.bat
```

### 3. 访问API服务
API服务将在 `http://localhost:8000` 上运行，可通过以下方式访问：
- 浏览器访问：http://localhost:8000/docs (查看API文档)
- API调用：按照上述接口说明进行调用

## 响应格式说明

不同类型的API端点返回不同格式的响应：
- **图片检测端点**：返回处理后的图片(JPEG格式)
- **批量检测端点**：返回JSON格式结果，包含每张图片的Base64编码结果
- **配置和控制端点**：返回JSON格式的成功/失败消息
- **视频流端点**：返回视频流数据(multipart/x-mixed-replace)

## 错误处理机制

所有端点在出错时会返回适当的HTTP状态码和错误信息：
- `400 Bad Request`：请求参数错误
- `404 Not Found`：请求的资源不存在
- `500 Internal Server Error`：服务器内部错误

错误响应格式：
```json
{
  "detail": "错误描述信息"
}
```

## 使用示例

### Python调用示例
```python
import requests

# 人员倒地检测
url = "http://localhost:8000/detect/fall"
files = {"file": open("test_image.jpg", "rb")}
response = requests.post(url, files=files)

# 保存检测结果
with open("result.jpg", "wb") as f:
    f.write(response.content)

# 区域入侵检测区域设置
region_url = "http://localhost:8000/set-region"
region_data = {
    "detector_type": "people",
    "width": 300,
    "height": 300,
    "x_offset": 50,
    "y_offset": -30
}
requests.post(region_url, data=region_data)

# 获取视频流
stream_url = "http://localhost:8000/stream/people"
# 在浏览器中打开此URL即可查看实时视频流
```

## 注意事项

1. 确保已安装所有依赖包：`pip install -r requirements.txt`
2. 确保系统已安装Python 3.7及以上版本
3. 视频流接口需要持续连接，适合在浏览器中直接访问
4. 批量检测时，建议控制文件数量避免超时
5. 区域设置仅对区域入侵检测有效
6. 所有接口均支持跨域请求(CORS)
7. 如需使用GPU加速，请确保已安装CUDA和cuDNN
