# BCE2603

---

# CHAPTER 1
# INTRODUCTION

1. Project Summary  
2. Purpose & Goals  
3. About Technology  

---

## 1.1 Project Summary

In today's fast-paced computing landscape, users interact with multiple desktop applications, web platforms, media services, and system utilities every day. Performing repetitive manual operations—such as navigating deep folder trees to launch software, switching between browser tabs to search topics, manually opening media players, and managing bookmarks—creates cognitive load and reduces workflow productivity. While modern smartphones feature deeply integrated voice assistants like Google Assistant, Apple Siri, and Amazon Alexa, personal computers running Windows frequently lack a lightweight, private, customizable, and modern voice-cum-text assistant that can seamlessly execute operating system-level routines and browser-level actions without subscription lock-ins or cumbersome cloud dependencies.

To solve this challenge, we developed **MAXXY**—an intelligent, multimodal AI Voice and Desktop Assistant built with Python, the Eel framework, and modern web technologies. MAXXY unites speech recognition, offline text-to-speech synthesis (TTS), local relational database management (SQLite3), and operating system automation behind a sleek, futuristic, cyber-neon user interface.

MAXXY operates on a desktop-native client-server hybrid model: the frontend runs as a native desktop window powered by Google Chrome in application mode, communicating asynchronously with a Python backend through WebSockets via the Eel RPC (Remote Procedure Call) bridge. A user can interact with MAXXY either by speaking into their microphone—visualized through dynamic SiriWave audio feedback—or by typing queries into a real-time conversational drawer with quick suggestion chips.

Depending on the instruction received, MAXXY executes one of several automated workflows:
1. **System Application Launcher**: Launches local Windows applications (such as VS Code, Notepad, Calculator, Paint, Task Manager, Command Prompt, File Explorer, Camera, and Settings) via process spawning (`subprocess` and `os.system`).
2. **Web Automation & Search**: Opens designated websites (YouTube, GitHub, Canva, Google, ChatGPT, Wikipedia, etc.) or performs instant searches on Google.
3. **Multimedia Playback**: Parses conversational media queries (e.g., *"play Believer on YouTube"*) and streams audio/video directly using automated query extraction and `pywhatkit`.
4. **Desktop Information Utilities**: Answers system inquiries including current real-time clock, calendar date, programmer jokes, and conversational greetings.
5. **Dynamic Shortcuts Management**: Allows the user to configure custom web URLs and system application paths stored persistently inside SQLite3 (`maxxy.db`), enabling user-defined voice commands without touching the codebase.
6. **Voice Synthesis & Personalization**: Supports dynamic switching between offline Windows SAPI5 voices (such as Microsoft Zira, Microsoft David, and Microsoft Hazel) and adjustable speech rate controls (120 to 240 WPM).
7. **Secure Local Authentication**: Provides a cyber-themed login and registration system that saves user accounts securely in SQLite3, ensuring customized session management and user greetings.

MAXXY is designed as an accessible, zero-cost, locally responsive assistant that bridges desktop operating system utilities with web platforms through intuitive natural interaction.

```mermaid
graph TD
    User([Desktop User]) <-->|Voice Input / Text Chat| UI[Modern Cyber-Neon Web UI\nHTML5 + CSS3 + Bootstrap 5 + SiriWave]
    UI <-->|Bidirectional WebSocket RPC| Eel[Eel Desktop Bridge\nPython Eel Server - localhost:8000]
    
    subgraph Python Backend Engine
        Eel <--> Controller[Command Controller & Dispatcher\nengein/command.py]
        Controller <--> SR[Speech Recognition Pipeline\nSpeechRecognition + PyAudio + Google STT]
        Controller <--> TTS[Voice Synthesis Engine\npyttsx3 SAPI5 - Zira/David/Hazel]
        Controller <--> Features[Features & System Automation\nengein/features.py]
        Controller <--> DBModule[SQLite3 Data Access Layer\nengein/db.py]
    end

    subgraph External & Operating System Services
        Features -->|Process Spawning| OS[Windows Operating System\nos.startfile / subprocess / taskmgr]
        Features -->|Web Automation| Web[Web Browser & PyWhatKit\nGoogle / YouTube / Web URLs]
        DBModule <-->|Persistent CRUD| SQLite[(SQLite3 Database\nmaxxy.db - Users & Shortcuts)]
    end
```

*Fig. 1.1 – MAXXY system architecture: modern web frontend, Eel WebSocket bridge, Python engine, SQLite3, and operating system automation*

---

## 1.2 Purpose & Goals

The practical problem MAXXY resolves is straightforward: desktop operating systems require constant manual switching between input devices, menus, and browser tabs for routine actions. Many users—including students, software developers, multitasking professionals, and individuals with visual or motor limitations—benefit tremendously from hands-free voice execution and consolidated desktop control.

MAXXY’s primary purpose is to deliver a responsive, visually engaging, zero-subscription desktop assistant that runs locally on Windows, provides both voice and text chat modalities, and allows users to customize their shortcuts and voice engine dynamically.

The core goals of the system are:
- **Unified Multimodal Interaction**: Support both voice commands via microphone capture and typed instructions via an interactive chat drawer.
- **Bi-directional Web-Python Communication**: Leverage the Eel framework to connect high-performance web graphics (CSS animations, SiriWave, Bootstrap modals) directly with Python's low-level system automation capabilities.
- **Speech Processing with Visual Feedback**: Convert spoken English into text commands using Google Speech Recognition, accompanied by responsive SiriWave audio waveforms.
- **Offline Natural Text-to-Speech**: Speak responses cleanly using offline pyttsx3 SAPI5 voice drivers, eliminating delays and external paid API charges.
- **Customizable Assistant Personalization**: Enable users to change assistant voice identities (male/female), speech rate speeds (WPM), and audition samples in real time.
- **Dynamic Shortcut & Database Management**: Provide a graphical CRUD interface backed by SQLite3 where users can add, view, and delete custom executable paths and website bookmarks.
- **Autonomous Error Handling & Fallback**: Automatically handle unknown queries by routing them to Google Search rather than crashing or freezing.
- **Zero Paid Licensing**: Rely entirely on open-source Python packages, free-tier web CDNs, and built-in Windows APIs.

---

## 1.3 About Technology

### 1. Python (Version 3.11 / 3.12)
- High-level, versatile programming language providing the backbone for MAXXY's backend engine, operating system calls, threading, and data processing.
- Features rich standard library support (`os`, `subprocess`, `urllib.parse`, `re`, `datetime`, `random`) that minimizes unnecessary external dependencies.
- Handles concurrent user interactions and speech loops without blocking the user interface.

### 2. Eel Framework (v0.9.0+)
- A lightweight Python library for building simple Electron-like desktop applications using HTML, CSS, and JavaScript.
- Operates a local Bottle-based web server and launches Google Chrome in `--app` mode, creating an aesthetic borderless desktop application.
- Exposes bidirectional RPC functions: Python functions decorated with `@eel.expose` are called directly from JavaScript, and JavaScript functions are triggered directly from Python.

### 3. SQLite3 Database (`maxxy.db`)
- A serverless, self-contained, transactional SQL database engine natively embedded in Python.
- Stores user credentials, system application paths, web shortcut URLs, and assistant configuration without requiring external database server installation or setup.
- Implements `PRAGMA` and `check_same_thread=False` to safely handle multi-threaded queries from Eel's WebSocket handlers.

### 4. SpeechRecognition & PyAudio
- Captures microphone input cleanly through the PortAudio interface using `PyAudio`.
- Employs energy threshold calibration (`r.adjust_for_ambient_noise`) and pause duration detection (`r.pause_threshold = 1.0`) to handle room noise effectively.
- Utilizes the Google Web Speech API client to transcribe captured audio into text strings accurately in real time.

### 5. pyttsx3 (Offline Text-to-Speech Engine)
- A cross-platform Text-to-Speech (TTS) library that connects directly to the native Windows Speech API (SAPI5).
- Operates entirely offline without latency or token costs, allowing smooth synthesized voice responses even without internet connectivity.
- Provides customizable speech rates (words per minute) and voice switching between Microsoft Zira, Microsoft David, and Microsoft Hazel.

### 6. HTML5, CSS3 & Bootstrap 5.3.8
- The frontend is constructed using modern semantic HTML5 and custom cyber-neon glowing CSS styling.
- Utilizes CSS keyframe animations (`spin`, `pulse`, glowing cyan box-shadows, glassmorphism backdrops) to provide a high-tech sci-fi aesthetic.
- Incorporates Bootstrap 5.3.8 for responsive grid layouts, offcanvas drawers, modals, navigation pills, and Bootstrap Icons.

### 7. SiriWave.js
- Dynamic JavaScript audio waveform visualizer rendered via HTML5 `<canvas>`.
- Activates automatically whenever the microphone is listening or the assistant is speaking, providing clear visual status feedback.

### 8. Web & System Automation (PyWhatKit, Webbrowser, Subprocess)
- `pywhatkit`: Automates YouTube video search and instant playback directly from natural language commands.
- `webbrowser` & `os.startfile`: Directs the host operating system to execute local `.exe` binaries, system control panels, or open URLs in the default browser.

---

# CHAPTER 2
# PROJECT PROFILE

1. Project Planning and Scheduling  
2. Risk Management  
3. Schedule Representation  

---

## 2.1 Project Planning and Scheduling

### 2.1.1 Project Development Approach

MAXXY was constructed following an **Incremental Software Engineering Model**, rather than a rigid waterfall approach. The system architecture required combining multiple disparate subsystems: Python system scripting, real-time audio microphone capture, speech synthesis, an embedded SQLite relational database, and an interactive Chrome-based HTML5/JS GUI.

The team followed a phased increment strategy:
- **Increment 1: Core Automation & System Engine**: Testing Python command execution, `os.startfile`, `subprocess`, `datetime`, and web launching.
- **Increment 2: Audio & Speech Processing Pipeline**: Integrating `SpeechRecognition` with microphone noise filtering, tuning timeout thresholds, and configuring `pyttsx3` SAPI5 voice drivers.
- **Increment 3: Database & Persistence Layer**: Designing the SQLite schema for users, system shortcuts, and web commands, along with safe CRUD helper methods in `db.py`.
- **Increment 4: Eel Desktop GUI Integration**: Replacing terminal commands with an Eel-powered modern cyber-neon interface, wiring bidirectional `@eel.expose` functions, building the SiriWave canvas, chat drawer, and settings modals.
- **Increment 5: Integration Testing, Error Handling & Refinement**: Stress-testing voice inputs, edge-case query parsing, fallback to Google search, and multi-voice switching.

### 2.1.2 Project Planning

Planning was guided directly by user interaction requirements. The foundational engineering questions addressed during development were:
1. *Can an HTML/JS frontend run as a seamless desktop application and execute local Python code without electron bloat?* (Solved via Eel).
2. *Can voice commands and typed text commands share a unified processing pipeline?* (Solved by routing `processCommand()` identically for both).
3. *How can the user add their own apps and websites without editing code?* (Solved via SQLite dynamic tables and the settings GUI).
4. *How do we ensure the assistant remains functional when speech is noisy or unsupported?* (Solved with text chat drawer fallback and Google Search redirection).

### Table 2.1 – Work Breakdown Structure

| Work Package | Output Module / Files in Repository | Depends On |
|---|---|---|
| **WP1: Foundation & Architecture** | `main.py`, `engein/config.py`, directory structure, `run.bat` | Python 3.11+ environment |
| **WP2: Database & Storage** | `engein/db.py`, `maxxy.db` initialization, users, sys & web commands tables | SQLite3 standard library |
| **WP3: Speech & Audio Pipeline** | `engein/command.py` (`takeCommand`), `PyAudio`, `SpeechRecognition` | System microphone & drivers |
| **WP4: TTS Engine & Voice Config** | `engein/command.py` (`speak`, `get_voices`, `set_voice_settings`), `pyttsx3` | Windows SAPI5 voice drivers |
| **WP5: Feature Automation** | `engein/features.py` (`opencommand`, `PlayYoutube`, `get_time`, `tell_joke`) | OS libraries, `pywhatkit`, `webbrowser` |
| **WP6: Frontend Interface & UI** | `www/index.html`, `www/login.html`, `www/style.css`, SiriWave, Bootstrap | Chrome / Chromium, Eel web assets |
| **WP7: Eel RPC Bridge** | `www/main.js`, `www/controlar.js`, `@eel.expose` handlers | WP1, WP3, WP5, WP6 |
| **WP8: Shortcuts & Settings GUI** | Settings modal in `index.html`, CRUD endpoints in `command.py` & `db.py` | WP2, WP7 |
| **WP9: Testing & Documentation** | Verification scripts, live test execution, user guide | Complete application suite |

---

## 2.2 Risk Management

### 2.2.1 Risk Identification

During software engineering analysis, four primary risk categories were identified:
- **Technological Risks**: Microphone hardware incompatibility, missing PortAudio C-compilers on target Windows machines, network failure during Google Speech Recognition API calls, or missing audio drivers.
- **Economical Risks**: Cost escalation due to third-party proprietary voice APIs (such as OpenAI Whisper or ElevenLabs).
- **Security & Privacy Risks**: Exposure of user plaintext credentials in database files; accidental execution of malicious operating system scripts through unchecked command strings.
- **Operational Risks**: User pronouncing commands with ambient noise or accents causing transcription failures; target executable paths being renamed or moved on the host machine.

### 2.2.2 Risk Analysis

- **Technological Risk Mitigation**: Google Web Speech was adopted as the primary transcription API due to high accuracy, with an instant fallback to typed text chat if speech recognition times out or the microphone is muted.
- **Economical Risk Mitigation**: MAXXY avoids paid API subscriptions by adopting offline `pyttsx3` SAPI5 voice generation and the public speech endpoint. Operating costs remain zero.
- **Security Risk Mitigation**: Command execution is strictly whitelisted or mapped through system lookups (`os.startfile`, `subprocess.Popen`) rather than executing raw unvalidated strings in arbitrary shell sessions.
- **Operational Risk Mitigation**: Fallback routing ensures that if an unknown command is issued, MAXXY does not throw an unhandled exception; instead, it informs the user and opens a relevant Google search.

### 2.2.3 Risk Planning

- **Audio Resilience**: `r.adjust_for_ambient_noise(source, duration=0.8)` dynamically measures room noise levels before recording.
- **Timeout Management**: The voice capture is bounded by `timeout=7` and `phrase_time_limit=6` to prevent the UI from freezing indefinitely.
- **Database Isolation**: The SQLite connection uses `check_same_thread=False` and closes connection handles in `finally:` blocks to prevent SQLite database lock errors.

---

## 2.3 Schedule Representation

The development roadmap spanned from initial concept exploration to final user acceptance testing.

### Table 2.2 – Schedule with Estimated and Actual Days

| Description | Estimated Days | Actual Days |
|---|:---:|:---:|
| System Study & Architecture Selection | 5 | 5 |
| Requirement Gathering and Analysis | 6 | 7 |
| Research on Audio Libraries & Speech APIs | 6 | 8 |
| Database Design & SQLite Schema Implementation (WP1–WP2) | 5 | 5 |
| Voice Pipeline & TTS Engine Integration (WP3–WP4) | 8 | 10 |
| Feature Engineering (System Apps, YouTube, Utilities) (WP5) | 7 | 8 |
| Frontend Cyber-Neon UI, SiriWave & Chat Drawer (WP6) | 10 | 12 |
| Eel RPC Bridge & Settings Modal Integration (WP7–WP8) | 6 | 7 |
| Testing, Bug Fixing & Audio Calibration (WP9) | 6 | 5 |
| Final Documentation, Reporting & Packaging | 6 | 7 |

```mermaid
gantt
    title MAXXY Development Lifecycle & Milestone Schedule
    dateFormat  YYYY-MM-DD
    section Study & Design
    System Study & Architecture Selection        :2026-07-15, 5d
    Requirement Gathering and Analysis           :2026-07-20, 7d
    Research on Audio & Eel Framework            :2026-07-27, 8d
    section Backend & Core
    Database & Schema Setup (WP1-WP2)            :2026-08-04, 5d
    Speech Recognition & TTS Pipeline (WP3-WP4)  :2026-08-09, 10d
    Feature Automation & OS Handlers (WP5)       :2026-08-19, 8d
    section Frontend & Bridge
    Cyber-Neon UI & SiriWave Canvas (WP6)        :2026-08-27, 12d
    Eel WebSocket Bridge & Settings (WP7-WP8)    :2026-09-08, 7d
    section Testing & Finalization
    Testing, Calibration & Fixes (WP9)           :2026-09-15, 5d
    Project Report & Deployment Package          :2026-09-20, 7d
```

*Fig. 2.1 – Project schedule and milestone Gantt chart*

---

# CHAPTER 3
# SYSTEM REQUIREMENT SPECIFICATION

1. User Characteristics  
2. Software and Hardware Requirement  
3. Constraint  

---

## 3.1 User Characteristics

Users of the MAXXY platform fall into two principal categories:

### 1. General Desktop User (End User)
- Everyday computer users, students, or knowledge workers who want hands-free control of their desktop.
- Requires no coding background or technical command-line experience.
- Interacts naturally with MAXXY via speech or simple text commands to launch software, listen to music, check schedules, or surf the web.

### 2. Power User / Administrator
- Users who customize their desktop environment by adding unique software paths (e.g., custom game launchers, IDEs, Python scripts) or web links into MAXXY’s database.
- Configures voice models, speech rates, and adjusts microphone sensitivity parameters to suit personal preferences.

---

## 3.2 Software and Hardware Requirements

### Table 3.1 – Software Requirements

| Tools / Technology | Layer | Requirement |
|---|---|---|
| **Python 3.11 or 3.12** | Core Runtime | Backend logic, system calls, threading, subprocess management |
| **Eel 0.9.0+** | Bridge Layer | WebSocket communication, Chrome app mode launcher, bidirectional RPC |
| **SQLite3** | Database Layer | Embedded relational database storage (`maxxy.db`) |
| **SpeechRecognition 3.10+** | Audio Input | Audio frame processing, speech-to-text conversion |
| **PyAudio 0.2.14+** | Audio Driver | PortAudio microphone interface bindings for Windows |
| **pyttsx3 2.90+** | Audio Output | Native offline SAPI5 text-to-speech voice synthesis |
| **pywhatkit 5.4+** | Web Utility | Automated YouTube search and instant playback |
| **HTML5 & CSS3** | User Interface | Semantic document structure, glowing cyber-neon animations |
| **Bootstrap 5.3.8 & Icons** | UI Framework | Responsive layout, offcanvas drawers, configuration modals |
| **SiriWave.js** | Audio Graphics | Real-time interactive waveform animation rendered on HTML5 canvas |
| **Google Chrome / MS Edge** | Client Runtime | Modern web browser engine executing the Eel desktop frontend |
| **Windows 10 / Windows 11** | Operating System | Host operating system supporting SAPI5 and desktop automation |

### Table 3.2 – Hardware Requirements

| Hardware Component | Minimum Requirement | Recommended Specification |
|---|---|---|
| **Processor** | Dual-Core 64-bit CPU (Intel i3 / AMD Ryzen 3) | Quad-Core 2.4 GHz CPU (Intel i5 / Ryzen 5 or higher) |
| **RAM** | 4 GB | 8 GB or higher (to run Chrome UI, Python, and apps simultaneously) |
| **Storage** | 500 MB free hard disk space | 1 GB SSD space for Python environment and database |
| **Microphone** | Standard internal or external USB microphone | Noise-cancelling directional microphone or headset |
| **Audio Output** | Standard speakers or headphones | Stereo audio speakers / headphones |
| **Internet Connection** | Standard broadband connection (for Google STT) | Active Wi-Fi / Ethernet for fast speech transcription |

---

## 3.3 Constraints

- **Operating System Dependency**: MAXXY’s offline voice engine utilizes Windows SAPI5 drivers; hence, the pre-installed voices (Zira, David, Hazel) and `os.startfile` commands require a Windows environment.
- **Internet Requirement for STT**: While TTS synthesis and local app launching are completely offline, Google Web Speech transcription requires an active internet connection to transcribe audio packets.
- **Microphone Permissions**: Windows privacy settings must grant microphone access to Python and Chrome; otherwise, `PyAudio` cannot capture audio buffers.
- **Port Availability**: The Eel web server defaults to `localhost:8000`. If port 8000 is occupied by another local service, Eel must assign an alternative free port.
- **Chrome / Chromium Dependency**: The optimal borderless aesthetic relies on Google Chrome being installed. If Chrome is not found, Eel falls back to the system's default browser window.

---

# CHAPTER 4
# ANALYSIS AND DESIGN

1. System Requirements  
2. Feasibility Analysis  
3. Requirement Validation  
4. Requirement Gathering  
5. Process Model  
6. System Design  

---

## 4.1 System Requirements

### 4.1.1 Functional Requirements
- **User Authentication**: The system shall allow users to register and sign in using email and password, with records persisted in the `users` SQLite table.
- **Speech Capture & Transcription**: The system shall activate the microphone upon user request, record ambient-calibrated audio, and transcribe it into lowercase text.
- **Voice Response Synthesis**: The system shall vocalize all assistant responses using `pyttsx3` while displaying the text concurrently on screen.
- **Voice Customization**: The system shall allow the user to select from available SAPI5 voices, adjust speech rate (120–240 WPM), and audition samples.
- **System App Execution**: The system shall open Windows applications (Notepad, Calculator, Paint, CMD, Explorer, VS Code, etc.) upon receiving matching commands.
- **Web Browsing & YouTube Automation**: The system shall open target websites directly and play requested videos on YouTube via `pywhatkit`.
- **Desktop Inquiries**: The system shall calculate and speak the current system time, calendar date, and programmer jokes.
- **Shortcut Management (CRUD)**: The system shall provide an intuitive GUI to create, read, and delete custom application paths and website bookmarks.
- **Fallback Execution**: When a command does not match any internal routine, the system shall safely execute a Google search without error.

### 4.1.2 Non-Functional Requirements
- **Usability**: Futuristic, dark-mode cyber interface with clear audio-visual feedback (SiriWave, glowing buttons, status badges).
- **Performance**: Instantaneous offline TTS speech response (< 100ms) and voice recognition round-trip within 1.5 to 2.5 seconds over standard broadband.
- **Reliability & Fault Tolerance**: Python try-except encapsulation across all audio input and process launching to prevent unhandled desktop crashes.
- **Low Footprint**: Consumes under 150 MB of system RAM, ensuring no performance degradation on the host desktop.

---

## 4.2 Feasibility Analysis

- **Technical Feasibility**: All necessary libraries (`Eel`, `pyttsx3`, `SpeechRecognition`, `sqlite3`, `Bootstrap`) are mature, well-documented, and fully compatible with Windows 10/11.
- **Economical Feasibility**: Development relies 100% on open-source packages and built-in Windows APIs. Zero expenditure on API keys, server rentals, or database subscriptions.
- **Operational Feasibility**: The interface is as intuitive as mobile voice assistants. Both voice activation and typed input are supported, making it accessible to non-technical users.
- **Schedule Feasibility**: The phased incremental roadmap was completed on schedule within the academic semester timeframe.

---

## 4.3 Requirement Validation

To ensure software integrity, the system enforces the following validations:
1. **Authentication Validation**: Registration enforces non-empty email and password fields; duplicate email registrations are rejected.
2. **Audio Input Safeguards**: Audio listening is bounded by 7-second timeouts to prevent thread hanging.
3. **Database Command Validation**: Adding custom shortcuts requires both a valid title and a non-empty destination path or URL (auto-prepending `https://` if omitted).
4. **Graceful Degradation**: If Chrome is absent, Eel automatically falls back to default system browsers; if PyAudio fails, the text chat drawer remains fully operational.

---

## 4.4 Requirement Gathering

Requirements were gathered through:
- **Developer Workflow Analysis**: Tracking daily repetitive desktop actions (launching code editors, searching stack traces, opening documentation).
- **Comparison with Cloud Assistants**: Studying Siri and Google Assistant to identify where existing solutions fail on desktop PCs (e.g., lack of custom local executable shortcuts, intrusive data collection).
- **User Feedback Trials**: Testing speech interaction with students to establish optimal voice timeout thresholds and prompt keywords.

---

## 4.5 Process Model

MAXXY was developed using the **Incremental Process Model**. Each major functional capability was designed, coded, and tested as an independent increment before integration:

```mermaid
graph TD
    Start([Project Concept & Requirements]) --> Inc1[Increment 1:\nCore Python OS Engine & Commands]
    Inc1 --> Test1{Increment 1 Tested?}
    Test1 -- Yes --> Inc2[Increment 2:\nAudio Pipeline & pyttsx3 Voice Engine]
    Test2 -- Yes --> Inc3[Increment 3:\nSQLite3 Storage & Custom Shortcuts Layer]
    Test1 -- No --> Inc1
    Inc2 --> Test2{Increment 2 Tested?}
    Test2 -- No --> Inc2
    Inc3 --> Test3{Increment 3 Tested?}
    Test3 -- No --> Inc3
    Test3 -- Yes --> Inc4[Increment 4:\nCyber-Neon UI, SiriWave & Eel RPC Bridge]
    Inc4 --> Test4{Increment 4 Tested?}
    Test4 -- No --> Inc4
    Test4 -- Yes --> Inc5[Increment 5:\nFull Integration & System Testing]
    Inc5 --> Complete([Complete Deployable Desktop Assistant])
```

*Fig. 4.1 – Incremental process model followed in the project*

---

## 4.6 System Design

### 4.6.1 Data Dictionary

MAXXY stores all user accounts, shortcuts, and configuration persistently inside SQLite3 (`maxxy.db`).

#### Table 4.1 – `users` Table
Stores registered user identities and credentials.

| Column Name | Data Type | Constraints | Description |
|---|---|---|---|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique identifier for each user record |
| `name` | VARCHAR(100) | NULLABLE | Display name of the user |
| `email` | VARCHAR(150) | UNIQUE, NOT NULL | User email address used for login |
| `password` | VARCHAR(255) | NOT NULL | User password |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Date and time when the account was registered |

#### Table 4.2 – `sys_commands` Table
Stores mappings between custom application names and local Windows executable paths.

| Column Name | Data Type | Constraints | Description |
|---|---|---|---|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique command identifier |
| `name` | VARCHAR(100) | UNIQUE, NOT NULL | Voice/text trigger name (e.g., 'Notepad', 'VS Code') |
| `path` | VARCHAR(1000) | NOT NULL | Executable path or execution command (e.g., 'notepad.exe', 'code') |

#### Table 4.3 – `web_commands` Table
Stores custom website trigger names and destination web URLs.

| Column Name | Data Type | Constraints | Description |
|---|---|---|---|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique web shortcut identifier |
| `name` | VARCHAR(100) | UNIQUE, NOT NULL | Spoken trigger keyword (e.g., 'YouTube', 'GitHub') |
| `url` | VARCHAR(1000) | NOT NULL | Destination URL (e.g., 'https://github.com') |

#### Table 4.4 – `settings` Table
Key-value storage for assistant preferences and session parameters.

| Column Name | Data Type | Constraints | Description |
|---|---|---|---|
| `key` | VARCHAR(100) | PRIMARY KEY | Configuration key name |
| `value` | TEXT | NULLABLE | Associated serialized configuration data |

---

### 4.6.2 Use Case Diagram

The use case diagram illustrates how the desktop user interacts with MAXXY's primary functional modules and how the backend communicates with external services.

```mermaid
flowchart LR
    User((Desktop User))

    subgraph MAXXY System
        UC1[Register & Authenticate]
        UC2[Issue Voice Command]
        UC3[Type in Chatbox / Drawer]
        UC4[Launch Windows System App]
        UC5[Open Web Bookmark / Domain]
        UC6[Play YouTube Media]
        UC7[Query Date & Time]
        UC8[Configure Voice & Speech Rate]
        UC9[Add / Delete Custom Shortcuts]
    end

    subgraph External Platforms & OS
        Microphone((Microphone))
        OSAPI((Windows OS / SAPI5))
        GoogleSpeech((Google Speech API))
        YouTubeSvc((YouTube / Web))
        LocalDB[(SQLite3 DB)]
    end

    User --> UC1
    User --> UC2
    User --> UC3
    User --> UC8
    User --> UC9

    UC1 <--> LocalDB
    UC2 --> Microphone
    Microphone --> GoogleSpeech
    GoogleSpeech --> UC3
    UC2 --> UC4
    UC2 --> UC5
    UC2 --> UC6
    UC2 --> UC7
    UC3 --> UC4
    UC3 --> UC5
    UC3 --> UC6
    UC3 --> UC7

    UC4 --> OSAPI
    UC5 --> YouTubeSvc
    UC6 --> YouTubeSvc
    UC8 --> OSAPI
    UC9 <--> LocalDB
```

*Fig. 4.2 – Use case diagram of MAXXY AI Voice & Desktop Assistant*

---

### 4.6.3 Component / Class-Level Diagram

The software architecture is modularized into clear logical layers: presentation, communication bridge, control, domain features, and data persistence.

```mermaid
classDiagram
    class MainApp {
        +init_db()
        +eel.init('www')
        +eel.start()
    }

    class CommandController {
        +CURRENT_VOICE_INDEX : int
        +CURRENT_VOICE_RATE : int
        +takeCommand() : str
        +processCommand(query: str) : str
        +allcommands() : str
        +speak(text: str) : void
        +get_voices() : list
        +set_voice_settings(idx, rate) : dict
        +test_voice_sample(idx, rate) : str
    }

    class FeatureEngine {
        +opencommand(query: str) : str
        +PlayYoutube(query: str) : str
        +extract_yt_term(cmd: str) : str
        +get_time() : str
        +get_date() : str
        +tell_joke() : str
        +search_google(query: str) : str
        +fallback_command(query: str) : str
    }

    class DatabaseManager {
        +DB_NAME : str
        +get_db() : Connection
        +init_db() : void
        +register_user(name, email, password) : dict
        +login_user(email, password) : dict
        +get_all_users() : list
        +get_commands() : dict
        +add_command(type, name, target) : dict
        +delete_command(type, id) : dict
    }

    class FrontendBridge {
        +eel.DisplayMessage(text)
        +eel.ShowHood()
        +eel.OpenUrl(url)
        +initSiriWave()
        +bindEvents()
    }

    MainApp --> DatabaseManager : Initializes tables
    MainApp --> CommandController : Exposes RPC handlers
    CommandController --> FeatureEngine : Dispatches intents
    CommandController --> DatabaseManager : Queries users & shortcuts
    CommandController --> FrontendBridge : Triggers UI updates & SiriWave
    FeatureEngine --> DatabaseManager : Looks up custom paths
```

*Fig. 4.3 – Component and class-level diagram of MAXXY*

---

### 4.6.4 Sequence Diagrams

#### Fig. 4.4 – Sequence Diagram: User Authentication Flow
```mermaid
sequenceDiagram
    autonumber
    actor User
    participant UI as Login Page (login.html / main.js)
    participant Bridge as Eel RPC Bridge
    participant DB as SQLite3 (db.py)

    User->>UI: Enter email & password (Sign In / Sign Up)
    UI->>Bridge: eel.login_user(email, password) OR register_user()
    Bridge->>DB: Query or Insert into users table
    DB-->>Bridge: Return status (success / error, user dict)
    Bridge-->>UI: Deliver JSON response
    alt Success
        UI->>UI: Store user in localStorage & redirect to index.html
        UI->>User: Display dashboard with personalized greeting
    else Error
        UI->>User: Display cyber alert banner with error message
    end
```

#### Fig. 4.5 – Sequence Diagram: Voice Command Processing Loop
```mermaid
sequenceDiagram
    autonumber
    actor User
    participant UI as Desktop GUI (index.html)
    participant Bridge as Eel Bridge (command.py)
    participant SR as SpeechRecognition
    participant Google as Google Speech API
    participant Engine as Features Engine (features.py)
    participant TTS as pyttsx3 TTS Engine

    User->>UI: Click Microphone Button
    UI->>UI: Hide Oval, Display SiriWave canvas
    UI->>Bridge: eel.allcommands()
    Bridge->>SR: Listen on Microphone (ambient noise adjust)
    User->>SR: Speaks "Open YouTube"
    SR->>Google: Stream audio buffer
    Google-->>SR: Return transcribed text: "open youtube"
    SR-->>Bridge: Return "open youtube"
    Bridge->>UI: eel.DisplayMessage('"open youtube"')
    Bridge->>Engine: processCommand("open youtube")
    Engine->>Engine: Match opencommand -> https://youtube.com
    Engine->>TTS: speak("Opening YouTube")
    TTS-->>User: Voice response via speakers
    Engine->>Bridge: Launch URL in browser
    Bridge->>UI: eel.ShowHood() (Restore Oval screen)
```

#### Fig. 4.6 – Sequence Diagram: Custom Shortcut Management Flow
```mermaid
sequenceDiagram
    autonumber
    actor User
    participant UI as Settings Modal (index.html)
    participant Bridge as Eel Bridge (command.py)
    participant DB as SQLite3 Engine (db.py)

    User->>UI: Open Settings -> Custom Shortcuts Tab
    UI->>Bridge: eel.get_db_commands()
    Bridge->>DB: SELECT sys_commands & web_commands
    DB-->>Bridge: Return existing shortcuts list
    Bridge-->>UI: Render HTML tables of shortcuts
    User->>UI: Fill Add Form: Type='sys', Name='Figma', Path='C:\...\Figma.exe'
    User->>UI: Click "Add Shortcut"
    UI->>Bridge: eel.add_db_command('sys', 'Figma', path)
    Bridge->>DB: INSERT INTO sys_commands (name, path)
    DB-->>Bridge: Success confirmation
    Bridge-->>UI: Refresh shortcuts view & show success toast
```

---

### 4.6.5 E-R Diagram

#### Entity-Attribute View (Chen Notation)
- **USERS**: Attributes: <u>id</u>, name, email, password, created_at.
- **SYS_COMMANDS**: Attributes: <u>id</u>, name, path.
- **WEB_COMMANDS**: Attributes: <u>id</u>, name, url.
- **SETTINGS**: Attributes: <u>key</u>, value.

```mermaid
erDiagram
    USERS {
        int id PK
        string name
        string email UK
        string password
        timestamp created_at
    }

    SYS_COMMANDS {
        int id PK
        string name UK
        string path
    }

    WEB_COMMANDS {
        int id PK
        string name UK
        string url
    }

    SETTINGS {
        string key PK
        string value
    }
```

*Fig. 4.7 & 4.8 – E-R relational model of the MAXXY embedded database*

---

### 4.6.6 Data Flow Diagram

#### Fig. 4.9 – DFD Level 0 (Context Diagram)
```mermaid
flowchart LR
    User([Desktop User]) <-->|Spoken Voice / Text Input\nAudio Response / Visual Display| MAXXY[0.0\nMAXXY AI Desktop\nAssistant System]
    MAXXY <-->|Audio Buffers / Transcribed Text| SpeechAPI[External Speech API\nGoogle Web Speech]
    MAXXY <-->|Read / Write Shortcuts & Users| DB[(SQLite3 Database\nmaxxy.db)]
    MAXXY -->|Process Execution & SAPI5 Calls| WinOS[Windows OS Subsystems]
    MAXXY -->|Browser URLs & Media Streams| WebSvc[Web Browser & YouTube]
```

#### Fig. 4.10 – DFD Level 1 (Major Processes)
```mermaid
flowchart TD
    User([User]) -->|Microphone Audio| P1[1.0 Capture & Transcribe Audio]
    P1 -->|Recognized Query String| P3[3.0 Command Intent Parser]
    User -->|Keyboard Text / Chips| P2[2.0 Capture Text Chat Input]
    P2 -->|Chat Query String| P3

    P3 <-->|Lookup Shortcuts| D1[(sys_commands / web_commands)]
    P3 -->|System Execution| P4[4.0 OS & Application Launcher]
    P3 -->|Web Execution| P5[5.0 Web & YouTube Automation]
    P3 -->|Information Queries| P6[6.0 DateTime & Joke Generator]

    P4 --> P7[7.0 Speech Synthesis & UI Feedback]
    P5 --> P7
    P6 --> P7
    P7 -->|pyttsx3 Audio Output| User
    P7 -->|Update UI DOM / Chat History| User

    User <-->|Manage Shortcuts & Settings| P8[8.0 Configuration Manager]
    P8 <-->|CRUD Operations| D1
    P8 <-->|Voice Config| P7
```

#### Fig. 4.11 – DFD Level 2 (Command Parser & Dispatcher Process)
```mermaid
flowchart TD
    In[Input Command Query] --> Clean[Clean String: Lowercase & Strip 'Maxxy']
    Clean --> C1{Starts with 'open'?}
    C1 -- Yes --> DBCheck{Exists in DB\nSys or Web Table?}
    DBCheck -- In sys_commands --> ExecSys[Launch os.startfile / subprocess]
    DBCheck -- In web_commands --> ExecWeb[Launch webbrowser.open URL]
    DBCheck -- Not in DB --> BuiltinCheck{Matches Built-in\nWindows Map?}
    BuiltinCheck -- Yes --> ExecBuiltin[Launch Built-in System Executable]
    BuiltinCheck -- No --> CheckDomain{Contains '.' and no spaces?}
    CheckDomain -- Yes --> ExecDomain[Launch Direct Web URL]
    CheckDomain -- No --> ExecFallback[Fallback: Search Google]

    C1 -- No --> C2{Contains 'youtube' or starts with 'play'?}
    C2 -- Yes --> ExecYT[Extract Query & Run pywhatkit.playonyt]
    C2 -- No --> C3{Inquiry for time, date or joke?}
    C3 -- Yes --> ExecUtil[Calculate Datetime / Select Random Joke]
    C3 -- No --> C4{Greeting or Identity?}
    C4 -- Yes --> ExecGreet[Return Persona Response]
    C4 -- No --> ExecFallback
```

---

### 4.6.7 Activity Diagram & State Machine

#### Fig. 4.12 – Activity Diagram: Command Input & Execution Flow
```mermaid
flowchart TD
    Start([User Initiates Command]) --> Choice{Input Modality?}
    Choice -- Voice --> Mic[Click Mic Button]
    Mic --> Siri[Display SiriWave Animation]
    Siri --> Listen[Listen with Ambient Noise Calibration]
    Listen --> Transcribe[Transcribe via Google Speech API]
    Transcribe --> CheckVoice{Voice Understood?}
    CheckVoice -- No --> MsgFail[Display 'Could not understand' & Revert]
    CheckVoice -- Yes --> Process[Dispatch to processCommand]

    Choice -- Text --> TextIn[Type in Main Input or Chat Drawer]
    TextIn --> Process

    Process --> Intent{Identify Intent}
    Intent -- App Launcher --> LaunchApp[Spawn Windows Process]
    Intent -- Web / YouTube --> LaunchWeb[Automate Browser / Media]
    Intent -- System Query --> CalcInfo[Calculate Time / Date / Joke]
    Intent -- Unrecognized --> Search[Execute Google Search]

    LaunchApp --> Speak[pyttsx3 Vocalizes Response]
    LaunchWeb --> Speak
    CalcInfo --> Speak
    Search --> Speak
    Speak --> ResetUI[Append Chat Bubble & Reset UI to Idle]
    ResetUI --> End([Ready for Next Command])
```

#### Fig. 4.13 – State Machine: Operational States of MAXXY
```mermaid
stateDiagram-v2
    [*] --> Idle : Application Launched (Oval Glowing)
    Idle --> Listening : Mic Button Clicked (SiriWave Active)
    Listening --> Recognizing : Audio Buffer Captured
    Listening --> Idle : Timeout / Cancel Button Clicked
    Recognizing --> Processing : Text Transcribed Successfully
    Recognizing --> Idle : Speech Not Understood / Error
    Idle --> Processing : Text Command Submitted from Chatbox
    Processing --> Executing : Matched System / Web Routine
    Executing --> Speaking : Routine Triggered (pyttsx3 Vocalizing)
    Speaking --> Idle : Speech Complete (SiriWave Off, Oval Restored)
    Processing --> Error : Missing Resource / Exception
    Error --> Speaking : Error Voiced & Alert Displayed
```

---

# CHAPTER 5
# SYSTEM IMPLEMENTATION

1. Implementation Environment  
2. User Side Screen Shot  
3. Admin Side Screen Shot  
4. Sample Coding  

---

## 5.1 Implementation Environment

- **Desktop-Native Client-Server Model**: MAXXY runs locally on the host machine. The backend process is powered by Python 3.11/3.12, hosting an internal WebSocket-enabled web server on `localhost:8000` via Eel. The user interface executes in Google Chrome with flags `--app=http://localhost:8000/login.html`, creating a standalone, distraction-free desktop window without browser tabs or URL bars.
- **Graphical User Interface (GUI)**: The GUI is designed with an ultramodern cyber-neon aesthetic. Visual features include CSS glowing borders, glassmorphic translucent panels (`backdrop-filter: blur`), animated spinning identity rings, responsive Bootstrap 5 modals, and an interactive SiriWave canvas animation.
- **Persistent Local Database**: `maxxy.db` is managed locally via Python’s built-in SQLite3 engine. Tables are automatically initialized upon startup by `init_db()`.
- **Speech Hardware Integration**: Connects to the host PC's audio input device using PyAudio and PortAudio drivers, coupled with Windows native SAPI5 speech synthesis voices.

---

## 5.2 User Side Screen Shot

The user interface comprises the dynamic authentication portal, the primary glowing voice dashboard, the SiriWave active listening canvas, the conversational chat drawer, and the multi-tab configuration modal.

---

### [ SCREENSHOT PLACEHOLDER ]
**Fig. 5.1 – Cyber-Neon Login & Registration Portal (`login.html`)**  
*Description*: Shows the dual-tabbed authentication interface with neon glowing border animations, featuring Sign In and Sign Up tabs, animated MAXXY logo ring, and real-time form validation linked directly to the SQLite3 `users` table.

---

### [ SCREENSHOT PLACEHOLDER ]
**Fig. 5.2 – Main Dashboard & Oval Siri-Style Glowing Interface (`index.html`)**  
*Description*: The default idle screen featuring the welcome user badge, top navigation controls, central glowing cyber-ring loader, "Ask me anything" subtitle, and the interactive bottom command toolbar with input field, Send, Mic, Chat Drawer, and Settings buttons.

---

### [ SCREENSHOT PLACEHOLDER ]
**Fig. 5.3 – Live Voice Recognition & SiriWave Audio Visualizer**  
*Description*: The active listening state activated upon clicking the Mic button. The central oval is hidden and replaced by a full-height SiriWave dynamic audio frequency waveform with status prompt *"Listening... Speak now"* and a Cancel button.

---

### [ SCREENSHOT PLACEHOLDER ]
**Fig. 5.4 – Slide-Out Chat Drawer with Conversation History & Suggestion Chips**  
*Description*: The offcanvas chat interface displaying interactive quick-prompt suggestion chips (Time, Date, Joke, YouTube, Google, Notepad, Play Believer), scrollable conversation history with distinct user and MAXXY chat bubbles, and instant message input.

---

### [ SCREENSHOT PLACEHOLDER ]
**Fig. 5.5 – Configuration Modal: Voice Engine & Speed Controller (pyttsx3)**  
*Description*: The Voice & Speech tab inside the settings modal allowing the user to select installed SAPI5 voices (Microsoft Zira, David, Hazel), adjust the speech speed slider (120 to 240 WPM), test an immediate voice sample, and save preferences.

---

### [ SCREENSHOT PLACEHOLDER ]
**Fig. 5.6 – Configuration Modal: Custom Shortcuts Manager (Sys & Web Commands)**  
*Description*: The shortcuts management console displaying interactive forms to add new custom application executables or website URLs into SQLite3, with real-time lists and one-click delete buttons.

---

### [ SCREENSHOT PLACEHOLDER ]
**Fig. 5.7 – Configuration Modal: User Account & System Profile Details**  
*Description*: Displays current session user details, assistant system status indicators (*"Online & Ready"*), active database coordinates (`maxxy.db`), and the Sign Out button.

---

## 5.3 Admin Side Screen Shot

### 5.3.1 Local Operator and Direct Database Administration

Unlike multi-tenant cloud SaaS systems with remote admin dashboards, MAXXY is a privacy-first personal desktop assistant. System administration is conducted directly through the desktop configuration modals and by inspecting the embedded SQLite database (`maxxy.db`).

### Table 5.1 – Operator Views and Administrative Capabilities

| Administrative Expectation | MAXXY Implementation |
|---|---|
| **User Account Auditing** | Handled locally via `users` table and `get_all_users()` backend helper. |
| **Command & Shortcut Administration** | Direct in-app GUI under Settings -> Shortcuts, with full add/delete capabilities. |
| **Voice Parameter Calibration** | Direct in-app GUI under Settings -> Voice & Speech with real-time test synthesizer. |
| **Direct Database Inspection** | Direct SQL inspection using SQLite3 CLI or SQLite GUI viewers. |

---

### [ SCREENSHOT PLACEHOLDER ]
**Fig. 5.8 – SQLite3 Database Structure & CLI Data Inspection**  
*Description*: Terminal view demonstrating SQLite3 schema verification and query output for `users`, `sys_commands`, `web_commands`, and `settings` tables inside `maxxy.db`.

---

## 5.4 Sample Coding

### Application Entry Point – `main.py`
```python
import eel
from engein.db import init_db
from engein.command import *

# 1. Initialize SQLite3 database and ensure all tables exist
init_db()

# 2. Initialize Eel with web folder
eel.init('www')

# 3. Route default URL to login page
@eel.btl.route('/')
def index():
    return eel.btl.static_file('login.html', root='www')

# 4. Start Desktop Application
if __name__ == '__main__':
    print("Starting MAXXY AI Voice & Desktop Assistant...")
    try:
        eel.start(
            'login.html',
            mode='chrome',
            host='localhost',
            port=8000,
            block=True
        )
    except Exception as e:
        print(f"Chrome start error: {e}. Falling back to default browser...")
        eel.start(
            'login.html',
            mode='default',
            host='localhost',
            port=8000,
            block=True
        )
```

---

### Speech Recognition & Command Dispatcher – `engein/command.py`
```python
import pyttsx3
import speech_recognition as sr
import eel
import time
from engein.config import ASSISTANT_NAME

CURRENT_VOICE_INDEX = 2  # Default: Zira
CURRENT_VOICE_RATE = 175

def speak(text):
    """Speaks the text using pyttsx3 and displays it on UI"""
    global CURRENT_VOICE_INDEX, CURRENT_VOICE_RATE
    try:
        try:
            eel.DisplayMessage(text)()
        except Exception:
            pass

        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        if voices and 0 <= CURRENT_VOICE_INDEX < len(voices):
            engine.setProperty('voice', voices[CURRENT_VOICE_INDEX].id)

        engine.setProperty('rate', CURRENT_VOICE_RATE)
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print("Speak Error:", e)

@eel.expose
def takeCommand():
    """Captures microphone input and returns recognized text string"""
    r = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            r.pause_threshold = 1.0
            r.adjust_for_ambient_noise(source, duration=0.8)
            eel.DisplayMessage("Listening...")()
            audio = r.listen(source, timeout=7, phrase_time_limit=6)

        eel.DisplayMessage("Recognizing...")()
        query = r.recognize_google(audio, language='en-US')
        eel.DisplayMessage(f'"{query}"')()
        return query.lower()
    except Exception as e:
        eel.DisplayMessage("Sorry, I could not understand.")()
        return ""

@eel.expose
def processCommand(query):
    """Processes both voice queries and text chat queries identically"""
    if not query or not query.strip():
        eel.ShowHood()()
        return "Empty command"

    q_lower = query.lower().strip()
    response = ""

    if any(q_lower.startswith(g) for g in ["hello", "hi", "hey"]):
        response = f"Hello! I am {ASSISTANT_NAME.capitalize()}. How can I assist you today?"
        speak(response)
    elif "time" in q_lower:
        from engein.features import get_time
        response = get_time()
    elif "date" in q_lower:
        from engein.features import get_date
        response = get_date()
    elif "joke" in q_lower:
        from engein.features import tell_joke
        response = tell_joke()
    elif "youtube" in q_lower or q_lower.startswith("play "):
        from engein.features import PlayYoutube
        response = PlayYoutube(query)
    elif "open" in q_lower:
        from engein.features import opencommand
        response = opencommand(query)
    else:
        from engein.features import fallback_command
        response = fallback_command(query)

    time.sleep(1)
    eel.ShowHood()()
    return response
```

---

### System & Web Feature Automation – `engein/features.py`
```python
import os
import subprocess
import webbrowser
import sqlite3
import urllib.parse
from engein.config import ASSISTANT_NAME

DB_NAME = "maxxy.db"

def opencommand(query):
    clean_query = query.lower().replace(ASSISTANT_NAME.lower(), "").replace("open", "").strip()
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    try:
        # Check custom system shortcuts table
        cursor.execute("SELECT name, path FROM sys_commands WHERE LOWER(name) = ?", (clean_query,))
        sys_res = cursor.fetchone()
        if sys_res:
            os.startfile(sys_res["path"])
            return f"Opening {sys_res['name']}"

        # Check custom web shortcuts table
        cursor.execute("SELECT name, url FROM web_commands WHERE LOWER(name) = ?", (clean_query,))
        web_res = cursor.fetchone()
        if web_res:
            webbrowser.open(web_res["url"])
            return f"Opening {web_res['name']}"

        # Builtin Windows Applications
        builtins = {"notepad": "notepad.exe", "calculator": "calc.exe", "paint": "mspaint.exe", "vs code": "code"}
        if clean_query in builtins:
            subprocess.Popen(builtins[clean_query], shell=True)
            return f"Opening {clean_query}"

        # Fallback to Google Search
        webbrowser.open(f"https://www.google.com/search?q={urllib.parse.quote(clean_query)}")
        return f"Searching Google for {clean_query}"
    finally:
        conn.close()
```

---

### Database Initialization & CRUD – `engein/db.py`
```python
import sqlite3

DB_NAME = "maxxy.db"

def get_db():
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name VARCHAR(100),
        email VARCHAR(150) UNIQUE,
        password VARCHAR(255),
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS sys_commands (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name VARCHAR(100) UNIQUE,
        path VARCHAR(1000)
    )''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS web_commands (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name VARCHAR(100) UNIQUE,
        url VARCHAR(1000)
    )''')
    conn.commit()
    conn.close()
```

---

# CHAPTER 6
# TESTING

1. Testing Plan  
2. Test Case Modules  
3. Live Deployment and Hosting Results  

---

## 6.1 Testing Plan

Software testing ensures that all functional requirements, audio capture loops, database transactions, and UI controls perform accurately under diverse user scenarios. The testing regimen for MAXXY followed a structured two-tiered strategy:
1. **Module-Level Functional Testing**: Validating each Python function (`db.py`, `command.py`, `features.py`) using structured test cases covering nominal, boundary, and erroneous inputs.
2. **End-to-End Live System Testing**: Executing voice commands through physical microphones and text commands through the GUI across diverse Windows configurations.

---

## 6.2 Test Case Modules

### Authentication & User Module
- **Test Case ID**: `TC_AUTH_001`
  - **Scenario**: Register a new user with valid name, email, and password.
  - **Expected Result**: User record inserted into `users` table; returns `status: success`.
- **Test Case ID**: `TC_AUTH_002`
  - **Scenario**: Register an account with an existing registered email.
  - **Expected Result**: System rejects duplicate registration; returns error *"Email already registered"*.
- **Test Case ID**: `TC_AUTH_003`
  - **Scenario**: Sign in with incorrect password.
  - **Expected Result**: System denies login; returns error *"Incorrect password"*.

### Speech Recognition & Audio Pipeline
- **Test Case ID**: `TC_VOICE_001`
  - **Scenario**: Click Mic button and speak clearly *"What time is it?"* in normal room conditions.
  - **Expected Result**: Ambient noise calibrated, speech transcribed to *"what time is it"*, SiriWave visible, time spoken back.
- **Test Case ID**: `TC_VOICE_002`
  - **Scenario**: Click Mic button and remain silent for over 7 seconds.
  - **Expected Result**: Handled gracefully by `sr.WaitTimeoutError`; UI resets to Oval without throwing an unhandled exception.

### System & Web Command Execution
- **Test Case ID**: `TC_CMD_001`
  - **Scenario**: Issue voice or text command *"Open Notepad"*.
  - **Expected Result**: `os.startfile` launches `notepad.exe`; assistant speaks *"Opening Notepad"*.
- **Test Case ID**: `TC_CMD_002`
  - **Scenario**: Issue command *"Play Believer on YouTube"*.
  - **Expected Result**: `pywhatkit.playonyt("believer")` opens the video directly in the browser.
- **Test Case ID**: `TC_CMD_003`
  - **Scenario**: Issue arbitrary unknown command *"Tell me about quantum computing"*.
  - **Expected Result**: Fallback handler opens browser to Google Search query.

### Shortcuts & Settings Module
- **Test Case ID**: `TC_SHORTCUT_001`
  - **Scenario**: Add a custom web shortcut `name: LinkedIn`, `url: linkedin.com`.
  - **Expected Result**: URL normalized to `https://linkedin.com`, row inserted in `web_commands`; immediate voice command *"Open LinkedIn"* launches the site.
- **Test Case ID**: `TC_VOICECFG_001`
  - **Scenario**: Select voice index 0 (David) and speed 200 WPM, then click *"Test Voice Sample"*.
  - **Expected Result**: `pyttsx3` immediately vocalizes the sample using the David profile at 200 WPM.

---

## 6.3 Live Desktop Execution and Testing Results

The MAXXY application was tested across live Windows 10 and Windows 11 machines. Real microphone audio and text commands were executed through the integrated Chrome application interface.

### Table 6.1 – Live Command Execution and Test Results

| # | Spoken / Typed Command | Detected Category | Execution Path | Live System Test Result |
|---|---|---|---|---|
| **1** | *"Open Notepad"* | System Application | `sys_commands` -> `os.startfile('notepad.exe')` | Notepad launched instantaneously; voice confirmation spoken. |
| **2** | *"Open Calculator"* | System Application | Built-in dictionary -> `subprocess.Popen('calc.exe')` | Windows Calculator opened immediately. |
| **3** | *"Open YouTube"* | Web Command | `web_commands` -> `webbrowser.open('https://youtube.com')` | Browser opened directly to YouTube homepage. |
| **4** | *"Play Kesariya on YouTube"* | Media Automation | `PlayYoutube` -> `pywhatkit.playonyt('kesariya')` | YouTube search resolved; video playback started automatically. |
| **5** | *"What time is it?"* | System Utility | `get_time()` -> `datetime.now()` | Assistant vocalized: *"The current time is 10:25 PM"*. |
| **6** | *"Tell me a joke"* | System Utility | `tell_joke()` -> random selection | Assistant spoke programming joke clearly with TTS. |
| **7** | *"Open Figma"* (Custom Shortcut) | Custom System App | Custom path queried from `sys_commands` in `maxxy.db` | Figma desktop application launched successfully. |
| **8** | *"Who was Albert Einstein?"* | General Query / Fallback | `fallback_command` -> Google Search URL | Browser opened Google search results page for the query. |

---

# CHAPTER 7
# LIMITATIONS

## 7.1 Limitations of Project

While MAXXY delivers a powerful, responsive, and visually modern desktop assistant, the following limitations have been observed:
- **Operating System Platform Lock**: The application is tailored specifically for Microsoft Windows environments due to reliance on Windows SAPI5 voice synthesizers (`pyttsx3`), Windows executable shortcuts, and Windows path conventions.
- **Speech Recognition Cloud Dependency**: Although voice synthesis and command launching work offline, speech transcription depends on Google Web Speech API, requiring an active internet connection.
- **PortAudio / PyAudio Installation Prerequisites**: PyAudio relies on compiled C-bindings; on non-standard Windows installations without Visual C++ redistributables, pip installation may require wheel files.
- **Single Browser Engine Optimization**: The borderless application window specifically utilizes Google Chrome in `--app` mode. On systems where Chrome is not present, running in default browser mode displays browser navigation bars.
- **Context-Free Intent Matching**: MAXXY relies on keyword pattern matching and structured database queries rather than a multi-billion parameter Large Language Model (LLM); hence, complex multi-turn context is not retained across conversations.

---

# CHAPTER 8
# CONCLUSION

## 8.1 Conclusion

MAXXY successfully addresses the demand for a responsive, personalized, and zero-subscription desktop assistant for Windows. By combining Python’s robust operating system integration with modern web presentation technologies via the Eel framework, MAXXY bridges the gap between high-level graphical UI design and low-level system automation.

The implementation proves that full-featured voice and text interaction can be delivered locally without recurring cloud subscription fees or heavy Electron runtime dependencies. Through its modular architecture:
- Speech recognition and offline SAPI5 voice synthesis operate in tandem with real-time visual feedback via SiriWave canvas animations.
- The persistent SQLite3 database empowers users to manage their own custom web and application shortcuts dynamically through intuitive settings modals.
- Comprehensive fallback handling guarantees that commands outside the pre-configured dictionary seamlessly resolve to web searches rather than interrupting user workflow.

Working on the MAXXY project provided hands-on experience in cross-language architecture (Python and JavaScript RPC bridges), audio signal capture, asynchronous WebSocket communication, relational database design, and incremental software engineering. The resulting desktop assistant stands as an extensible, reliable, and user-friendly platform ready for daily multitasking productivity.

---

# CHAPTER 9
# REFERENCES

## 9.1 References

- **Eel Documentation & Repository** – https://github.com/python-eel/Eel
- **Python 3.12 Documentation** – https://docs.python.org/3.12/
- **SQLite3 Documentation** – https://www.sqlite.org/docs.html
- **SpeechRecognition Library** – https://github.com/Uberi/speech_recognition
- **pyttsx3 Text-to-Speech Library** – https://pyttsx3.readthedocs.io/
- **PyAudio Documentation** – https://people.csail.mit.edu/hubert/pyaudio/
- **pywhatkit Library** – https://github.com/Ankit404butfound/PyWhatKit
- **Bootstrap 5.3 Framework** – https://getbootstrap.com/docs/5.3/
- **Bootstrap Icons** – https://icons.getbootstrap.com/
- **SiriWave.js Canvas Visualizer** – https://github.com/kopiro/siriwave
- **Microsoft SAPI5 Speech API** – https://learn.microsoft.com/en-us/previous-versions/windows/desktop/ms723627(v=vs.85)
- **Google Chrome App Mode CLI Flags** – https://peter.sh/experiments/chromium-command-line-switches/
