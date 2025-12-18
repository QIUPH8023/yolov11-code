from people_windows import PeopleDetection
import cv2

def main():
    """
    主函数，运行区域入侵检测系统
    """
    # 创建区域入侵检测实例
    detector = PeopleDetection()
    
    print("区域入侵检测系统启动中...")
    print("按 'q' 键退出程序")
    
    try:
        while True:
            # 获取处理后的帧
            frame = detector.process_frame()
            
            if frame is not None:
                # 显示结果窗口
                cv2.imshow("People Detection", frame)
                
                # 按 'q' 键退出程序
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
            else:
                print("无法获取视频帧")
                break
                
    except KeyboardInterrupt:
        print("程序被用户中断")
    except Exception as e:
        print(f"发生错误: {e}")
    finally:
        # 清理资源，释放摄像头和关闭所有窗口
        del detector
        cv2.destroyAllWindows()
        print("程序已退出")

if __name__ == "__main__":
    # 程序入口点
    main()
