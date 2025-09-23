import cv2
import sys
from threading import Thread
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton, QLabel
from PyQt5.QtCore import QThread, pyqtSignal
from yolov5.detect import run as yolo_detect
import yaml
import os

try:
    with open('config.yaml', 'r') as file:
        config = yaml.safe_load(file)
    print("Config loaded successfully:", config)
except FileNotFoundError:
    print("Error: config.yaml not found!")
    sys.exit(1)
except Exception as e:
    print(f"Error loading config: {str(e)}")
    sys.exit(1)

class VideoAnalyzer(QThread):
    progress_signal = pyqtSignal(str)
    
    def __init__(self, video_path):
        super().__init__()
        self.video_path = video_path
        print(f"VideoAnalyzer initialized with path: {self.video_path}")
    
    def run(self):
        try:
            self.progress_signal.emit("开始视频分析...")
            print("Starting YOLOv5 detection...")
            yolo_detect(
                weights=config['yolo']['weights'],
                source=self.video_path,
                imgsz=config['yolo']['img_size'],
                conf_thres=config['yolo']['conf_thres'],
                device='cpu',  # 明确指定 CPU
                save_txt=True,  # 确保输出
                exist_ok=True  # 避免输出目录冲突
            )
            self.progress_signal.emit("分析完成！")
            print("Detection completed.")
        except Exception as e:
            self.progress_signal.emit(f"错误: {str(e)}")
            print(f"Error in detection: {str(e)}")

class TacticalBoard(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("触式橄榄球分析系统")
        self.setGeometry(100, 100, 800, 600)
        
        # 主窗口和布局
        self.main_widget = QWidget()
        self.setCentralWidget(self.main_widget)
        self.layout = QVBoxLayout(self.main_widget)
        
        # UI 元素
        self.status_label = QLabel("准备分析")
        self.analyze_button = QPushButton("开始分析")
        self.layout.addWidget(self.status_label)
        self.layout.addWidget(self.analyze_button)
        
        # 连接按钮
        self.analyze_button.clicked.connect(self.start_analysis)
        
        # 从配置文件读取视频路径
        self.video_path = config['data']['video_path']
        print(f"Video path from config: {self.video_path}")
        
        # 启用 OpenCL 加速（仅在支持时使用）
        if cv2.ocl.haveOpenCL():
            cv2.ocl.setUseOpenCL(True)
            print("OpenCL acceleration enabled.")
        else:
            print("OpenCL not supported, using CPU.")
    
    def start_analysis(self):
        if not os.path.exists(self.video_path):
            self.status_label.setText("错误: 视频文件未找到!")
            self.analyze_button.setEnabled(True)
            return
        self.analyze_button.setEnabled(False)
        self.status_label.setText("初始化中...")
        print("Starting analysis thread...")
        
        # 在单独线程中开始分析
        self.analyzer_thread = VideoAnalyzer(self.video_path)
        self.analyzer_thread.progress_signal.connect(self.update_status)
        self.analyzer_thread.finished.connect(self.analysis_finished)
        self.analyzer_thread.start()
    
    def update_status(self, message):
        self.status_label.setText(message)
        print(f"Status updated: {message}")
    
    def analysis_finished(self):
        self.analyze_button.setEnabled(True)
        self.status_label.setText("准备分析")
        print("Analysis thread finished.")

def main():
    # 创建输出目录
    os.makedirs(config['data']['output_dir'], exist_ok=True)
    print(f"Output directory created: {config['data']['output_dir']}")
    
    # 启动应用程序
    app = QApplication(sys.argv)
    window = TacticalBoard()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()