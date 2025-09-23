# Touch Rugby Analysis System

## Overview
This project provides a touch rugby analysis system using YOLOv5 for video analysis and PyQt5 for an interactive tactical board interface.

## Requirements
- Windows 11 (21H2 or higher)
- Python 3.8.10
- NVIDIA GPU (optional, for CUDA acceleration)
- 20GB free storage

## Setup Instructions
1. **Install Python**:
   - Download and install Python 3.8.10 from [python.org](https://www.python.org/downloads/)
   - Ensure `Add Python to PATH` is checked during installation

2. **Install Git**:
   - Download and install Git from [git-scm.com](https://git-scm.com/download/win)

3. **Create Virtual Environment**:
   ```powershell
   python -m venv C:\rugby_venv
   C:\rugby_venv\Scripts\activate
   ```

4. **Install Dependencies**:
   ```powershell
   pip install torch==1.8.1+cu111 torchvision==0.9.1+cu111 -f https://download.pytorch.org/whl/torch_stable.html
   pip install opencv-python pyqt5 pandas matplotlib
   ```

5. **Install YOLOv5**:
   ```powershell
   git clone https://github.com/ultralytics/yolov5
   cd yolov5
   pip install -r requirements.txt
   ```

## Project Structure
```
rugby_analyzer/
├── data/
│   ├── videos/       # Input video files
│   └── models/       # Pre-trained YOLOv5 models
├── src/
│   ├── analysis/     # Video analysis scripts
│   └── tactical/     # Tactical board scripts
├── config.yaml       # Configuration file
├── main.py           # Main application entry
└── README.md         # Project documentation
```

## Running the Application
1. Ensure `input.mp4` is placed in `data/videos/`
2. Run the application:
   ```powershell
   python main.py
   ```
3. Click "Start Analysis" to process the video using YOLOv5

## Building Executable
```powershell
pip install pyinstaller
pyinstaller --onefile --windowed main.py
```

## Troubleshooting
- **DLL Load Error**: Install [VC++ Redistributable](https://aka.ms/vs/17/release/vc_redist.x64.exe)
- **Slow Performance**: Reduce `img_size` in `config.yaml` to 320
- **UI Lag**: Ensure OpenCL is enabled (`cv2.ocl.setUseOpenCL(True)`)