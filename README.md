# JARVIS – AI-Powered Voice-Controlled Desktop Assistant

An AI-powered desktop assistant inspired by Iron Man's JARVIS, combining voice recognition, Python-based desktop automation, real-time system monitoring, and interactive 3D visualization.

## Overview

JARVIS is a desktop assistant designed to make computer interaction easier through voice commands and an interactive graphical interface.

The system integrates a JavaScript frontend with a Python backend to recognize spoken commands, execute desktop operations, retrieve system information, and provide spoken responses.


## Project Screenshots

### Main JARVIS Interface
![JARVIS Main Interface](screenshots/jarvis-main.png)

### Voice Command System
![Voice Command](screenshots/voice-command.png)

### System Monitoring
![System Monitor](screenshots/system-monitor.png)

### System Status
![System status](screenshots/system-status.png)

### Type Command System
![Type Command](screenshots/type-command.png).


## Features

- Voice-controlled desktop interaction
- Speech-to-text using the Web Speech API
- Text-to-speech responses
- Python-based command processing
- Desktop application launching
- Window minimization, restoration, and maximization
- Real-time CPU and RAM monitoring
- Interactive 3D Earth visualization using Three.js
- Frontend and backend communication through REST APIs
- Windows startup automation

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend and desktop automation |
| JavaScript | Frontend logic and voice interaction |
| HTML & CSS | User interface |
| Three.js | 3D Earth visualization |
| Web Speech API | Speech recognition |
| Speech Synthesis API | Voice responses |
| REST API | Frontend-backend communication |
| Windows APIs | Desktop and window management |

## System Architecture

1. **Voice Input:** Captures commands through the microphone.
2. **Speech Recognition:** Converts spoken commands into text.
3. **Command Processing:** Processes the recognized text.
4. **Backend Execution:** Python executes the requested desktop operation.
5. **Response Generation:** Returns the result to the frontend.
6. **Voice Feedback:** JARVIS responds through speech synthesis.

## Dataset

The current implementation does not require a custom machine-learning training dataset.

It uses:
- Live microphone input for voice commands.
- Speech recognition output for textual commands.
- System monitoring data for CPU and RAM information.
- An Earth texture image for 3D visualization.

## Algorithms and Methods

- Speech-to-text conversion
- Text normalization
- Rule-based command matching
- Conditional command execution
- Python desktop automation
- REST API communication
- Real-time system monitoring
- 3D rendering using Three.js

**Note:** The current command-processing implementation is rule-based and does not use a custom-trained machine-learning model.

## Implementation Results

The following features have been implemented and tested:

- Interactive 3D Earth visualization.
- Voice command recognition.
- Spoken responses.
- Python backend integration.
- Desktop application launching.
- Window minimization and restoration.
- Active window maximization.
- CPU and RAM monitoring.
- Automatic backend startup through Windows Task Scheduler.

## My Contributions

- Designed the JARVIS assistant concept and system architecture.
- Developed the frontend interface.
- Implemented the interactive 3D Earth using Three.js.
- Integrated voice recognition and speech synthesis.
- Developed the Python backend.
- Implemented desktop automation commands.
- Integrated system monitoring.
- Connected frontend and backend through REST APIs.
- Tested and debugged system functionality.
- Configured Windows startup automation.

## Future Enhancements

- Wake-word detection.
- Fully automatic voice activation.
- Offline speech recognition.
- Local conversational AI integration.
- Hand gesture recognition.
- Advanced desktop automation.
- Extended holographic-style interaction.

## Installation and Execution

### Requirements

- Windows 10 or Windows 11
- Python
- Microsoft Edge or another supported browser

### Setup

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/JARVIS-AI-Desktop-Assistant.git
```

Open the project directory:

```bash
cd JARVIS-AI-Desktop-Assistant
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
python server.py
```

Open your browser and visit:

```text
http://localhost:8000
```

Alternatively, use the Windows launcher if included.

## Project Status

Core functionality implemented. Additional voice automation and AI capabilities are under development.

## Author

**Bhuvaneshwaran V.**

- GitHub: https://github.com/itzBHUVI
- LinkedIn: https://www.linkedin.com/in/bhuvaneshwaran-v-b414172a7/

---

*JARVIS – Bringing voice-controlled desktop interaction closer to reality.*
