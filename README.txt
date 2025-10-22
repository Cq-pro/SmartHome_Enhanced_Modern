语音控制虚拟家居系统（SmartHome_Enhanced_Modern）

《物联网与智能交互系统设计》 课程智能交互实验


 一、项目简介

本项目以语音交互为核心，实现了一个具备“感知—判断—响应”三层逻辑的**虚拟家居智能控制系统**。  
用户可通过语音指令或快捷键控制虚拟家居中的灯、风扇、窗户等对象，系统通过可视化界面与音效实时反馈状态变化，从而模拟物联网中人机环境的信息流交互过程。

该系统体现了物联网中“智能交互”的基本机制：
- 感知层：通过麦克风采集语音指令；
- 决策层：解析语音识别结果，匹配关键词并执行逻辑判断；
- 响应层：以界面动画和提示音的形式反馈执行结果。

二、实现说明

1. 开发环境
- Python 版本：3.10+
- 主要依赖库：
  pip install pygame SpeechRecognition pyaudio
平台：Windows 10/11

输入方式：麦克风语音

输出方式：界面动画 + 音效

2. 项目结构
SmartHome_Enhanced_Modern/
│
├─ smart_home.py           # 主程序
├─ README.md               # 项目说明文档（本文件）
├─ requirements.txt        # 环境依赖文件
└─ assets/                 # 素材资源文件夹
   ├─ lamp_on.png
   ├─ lamp_off.png
   ├─ fan.png
   ├─ window_open.png
   ├─ window_closed.png
   ├─ ding.wav
   └─ click.wav

三、启动程序
python smart_home.py
