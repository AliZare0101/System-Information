# System Information

A beginner-friendly command-line project written in Python to display basic system information and resource usage.

![System Information project preview](assets/system-information.png)

## Features

- **System Information:** Displays the device name, operating system, and OS release.
- **RAM Usage:** Displays total, available, used, and free memory, plus memory usage percentage.
- **CPU Usage:** Displays overall CPU usage, current/minimum/maximum frequency, and logical/physical core counts.
- **Disk Usage:** Displays total, used, and free disk space, plus disk usage percentage.
- **Interactive menu:** Lets the user select an operation or exit the program.
- **Basic input handling:** Handles non-numeric menu input and invalid menu choices.

## Requirements

- Python 3
- `psutil`

The `platform` module is included with Python. The `psutil` package must be installed.

## Installation

1. Clone this repository or download the project files.
2. Open a terminal in the project folder.
3. Install the required package:

   ```bash
   python -m pip install psutil
   ```

## Run

Run the program with:

```bash
python main.py
```

If your system uses `python3` instead of `python`, run:

```bash
python3 main.py
```

## Project Structure

```text
system-information/
├── main.py
├── README.md
└── assets/
    └── system-information.png
```

## Notes

- Disk usage is currently read from the `/` mount point, which is commonly the root filesystem on Linux.
- CPU frequency information may not be available on every device or operating system.
- This project is intended for learning Python, working with system information, and practicing small command-line projects.

## Built With

- Python
- psutil
- platform

---

**Monitor • Learn • Improve**
