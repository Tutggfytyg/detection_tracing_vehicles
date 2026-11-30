# Automated Incident Detection System

This automated incident detection system analyzes data from cameras to verify incidents that have happened.  
If an emergency situation arises, it sends alerts for the call.  

[Features](#features)  
[Demo](#demo)  
[how system works (example)](#how-system-works-example)  
[Tech Stack](#tech-stack)  
[Installation](#installation)  
[About dataset](#about-dataset)  

<a id="features"></a> 
## Features  
Detecting crashes and stopped or slow-moving vehicles.  
Detecting wrong-way drivers  
Detecting sudden traffic queues and congestion shows alert incidences as they happen  

<a id="demo"></a>
## Demo  
coming soon...  

<a id="how-System-Works-example"></a> 
## how system works (example)  
coming soon...  

<a id="tech-stack"></a>
## Tech Stack  

Python 3.14,  
uv — 0.12.5,  
OpenCV(python) – 5.0,  
pandas - 3.0.6,  
Pillow - 12.3.0,  
PyYAML - 6.0.3,  
Ultralytics - 8.4.208,
pytest — 9.2.0,
ruff — 0.16.8.

<a id="installation"></a>
## Installation  
1. execute in terminal or cmd - `git clone https://github.com/Tutggfytyg/detection_tracing_vehicles.git`  
2. go to project root folder - `cd detection_tracing_vehicles`
3. download all project dependency - `uv sync`
4. execute next command for load archived dataset — `uv run python -m src.vehicale_detection_tracing.data.load`
5. for unarchiving dataset — `uv run python -m scripts.extract_dataset data/raw/ua-detrac data/raw/unziped-ua-detrac`  
done.  

<a id="about-dataset"></a>
## About Dataset
UA-DETRAC it is dataset for detection and multi-object tracking (MOT) of vehicles in real road conditions.  
Main characteristics  
• Volume: 100 video sequences (over 10 hours of video) from 24 locations (including overpasses in Beijing and Tianjin).  
• Frames and markup: over 140,000 frames (960 × 540 pixels, 25 FPS) and 1.21 million annotated bounding box for 8,250 vehicles.  
• Sampling division: 60 videos for training (train) and 40 videos for testing (test).  
• Attributes and conditions: types of transport (passenger cars, buses, vans, others),  
lighting (cloudy, night, sunny, rain), scale, degree of occlusion and truncation  
Unarchived size is approximately 10.6 GB.
