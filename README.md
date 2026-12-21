# System Information Tool

A Python command-line utility that collects system, CPU, memory, disk, and network
information and prints the result as formatted JSON. It also saves a snapshot to
`device_info.json`.

## Collected information

- **System:** hostname, username, operating system, architecture, uptime, and
  Windows domain/workgroup status
- **CPU:** processor details, core counts, frequency, usage, statistics, times,
  and load averages
- **Memory:** physical memory and swap usage
- **Disk:** partitions, capacity and usage, and disk I/O counters
- **Network:** interface addresses, link statistics, and network I/O counters

## Requirements

- Python 3
- [psutil](https://pypi.org/project/psutil/)
- [py-cpuinfo](https://pypi.org/project/py-cpuinfo/)

## Installation

Clone the repository and create a virtual environment:

```powershell
git clone https://github.com/Cstay04/System-Information-Tool.git
cd System-Information-Tool

py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On macOS or Linux, activate the virtual environment with:

```bash
source venv/bin/activate
```

## Usage

Run the tool from the project directory:

```bash
python main.py
```

The JSON snapshot is displayed in the terminal and written to:

```text
device_info.json
```

## Output

The report contains a timestamp and five top-level sections:

```json
{
  "timestamp": "2026-12-21T18:28:27+08:00",
  "system": {},
  "cpu": {},
  "memory": {},
  "disk": {},
  "network": {}
}
```

Some fields may be `null` if the operating system or hardware does not expose
that value.

## Project structure

```text
main.py                  Application entry point
collectors/              System information collectors
utils/                   Formatting and JSON output helpers
requirements.txt         Python dependencies
```

## Privacy

The generated report can include the computer name, username, network addresses,
MAC addresses, disk layout, and Windows domain/workgroup details. Review the
output before sharing it.

## License

Add a license if you intend to distribute or allow reuse of this project.
