# AirLyzer
It's a simple drone flight log analyser (hence the name "AirLyzer") which reads the file in .csv format and outputs some basic flight data. 
A python Ardupilot based data flash log analyser for (.bin) files built from Scratch

Technologies used are:
    pymavlink - to read and convert .bin file to .csv file
    pandas - to save dataframe to .csv files and perform operations
    matplotlib - to plot graphs

AirLyzer parses raw binary telemetry logs directly using `pymavlink`, exports structured CSVs per message type, computes core flight statistics, and generates diagnostic plots.

## Sample Output
![Battery Voltage vs Time](plots/battery_voltage.png)

## Features

- **Log Inspection (`inspect_log.py`)**: Scans a raw `.bin` file and prints sample packets for telemetry streams (`GPS`, `BARO`, `BAT`, `MODE`, `VIBE`, `EV`, `MSG`).
- **Binary Parsing (`parser.py`)**: Extracts each message type into its own clean CSV inside `data/parsed/` to preserve native sample rates.
- **Analysis & Plotting (`analyze.py`)**: Calculates flight duration and maximum altitude (Baro & GPS), and plots battery voltage over relative flight time.

## Setup & Usage
- Clone the repo and create a virtual environment:
    `git clone [https://github.com/](https://github.com/)<your-username>/AirLyzer.git
    cd AirLyzer
    python -m venv venv
    venv\Scripts\activate`

- Install dependencies:
    `pip install -r requirements.txt`

- Add a flight log:
    `Place your ArduPilot .bin file at data/flight_log.bin (Note: Rename it to flight_log.bin).`

- Run the pipeline:
    `python inspect_log.py
    python parser.py
    python analyze.py`
    
## Project Structure

```text
AirLyzer/
├── data/               # Raw .bin log & parsed CSVs (gitignored)
├── plots/              # Generated flight diagnostic charts
├── inspect_log.py
├── parser.py
├── analyze.py
├── requirements.txt
└── README.md



