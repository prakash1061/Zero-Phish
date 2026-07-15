# Zero Phish: Real-Time Phishing Domain Filter

![Python](https://img.shields.io/badge/Python-3.13-blue)
![C](https://img.shields.io/badge/C-Engine-black)
![Flask](https://img.shields.io/badge/Flask-Web_Framework-green)
![Security](https://img.shields.io/badge/Security-URLhaus_Threat_Intel-red)

Zero Phish is a high-performance, full-stack cybersecurity application designed to detect malicious phishing domains in real-time. 

It bridges the gap between low-level system programming and modern web development by utilizing a **C-based Bloom Filter** for lightning-fast, space-efficient data lookups, wrapped in a **Python Flask** web interface.

## Key Features

* **O(1) Time Complexity Lookups:** The core engine is written in C using a custom Bloom Filter array, allowing for instant domain verification against millions of records without database lag.
* **Live Threat Intelligence:** Automatically connects to the [URLhaus API](https://urlhaus.abuse.ch/) to download and ingest thousands of currently active malware and phishing domains.
* **Zero-Configuration Cold Start:** Features an intelligent Python bootloader. On first run, it automatically compiles the C engine, downloads the threat feed, builds the binary database, and starts the web server.
* **PRG Pattern Architecture:** Implements Post/Redirect/Get routing to prevent form resubmission and ensure a seamless user experience.
* **Modern Web UI:** A clean, responsive dashboard for manual domain scanning.

## Technology Stack

* **Core Engine:** C (compiled via GCC)
* **Backend / Middleware:** Python 3.x, Flask, Subprocess, Requests
* **Frontend:** HTML5, CSS3, Jinja2 Templating
* **Data Structure:** Probabilistic Bloom Filter (`.db` binary storage)

## Quick Start 

Zero Phish is completely self-building. You do not need to manually compile the C code or seed the database. 

### Prerequisites
* Python 3.x installed
* GCC compiler installed and added to your system PATH

### Installation

1. Clone the repository:
   ```bash
   git clone [https://github.com/prakash1061/Zero Phish.git](https://github.com/prakash1061/Zero Phish.git)
   cd Zero Phish