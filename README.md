# Real-Time Multi-User Chat Application

A lightweight, real-time command-line chat application developed in Python utilizing socket networking and multithreading primitives. This project fulfills the Beginner Tier criteria for the Chat Application task track.

## 🚀 Features

- **Multi-Client Architecture:** A dedicated server orchestrates independent thread states for multiple connected terminals concurrently.
- **Bidirectional Communications:** Seamless, concurrent execution handles packet uploads and downloads without locking the IO loop.
- **Formatted Timestamps:** Messages automatically map localized metadata structures showing creation times (e.g., `[14:35] Alice: Hello`).
- **Graceful Fault Resiliency:** Connection disconnect loops cleanly clean up active resource objects on the server pipeline and alert other participants immediately.

## 🛠️ System Overview & Requirements

- **Language Engine:** Python 3.x
- **Core Library Dependancy:** Built natively via `socket`, `threading`, and `sys`. No external `pip` packagers are required.

## 💻 How to Run Locally

### Step 1: Initialize the Relay Host
Launch the server lifecycle pipeline inside a terminal:
```bash
python server.py
