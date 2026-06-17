## F1 AI Race Strategy Dashboard

This project is an interactive Formula 1 dashboard built with Streamlit, FastF1, and Plotly.

It lets you load a race session, view the track map, explore car positions lap by lap, animate race movement, and inspect lap-level data in a clean tab-based interface. The idea was to take raw F1 timing and telemetry data and turn it into something that feels closer to a real analytics product.

## Project Overview

Formula 1 race data is rich, but on its own it is not very easy to explore. This dashboard was built to make that data more visual and interactive.

With this app, you can:

- load a race session
- view the circuit layout
- check where drivers are on a selected lap
- animate how cars move through a lap
- inspect lap-by-lap race data in a table

## Features

## Overview Tab
- race summary KPIs
- winner
- fastest lap driver
- total drivers
- total race laps
- session information
- current driver positions table

# Track View Tab
- track map visualization
- car positions for a selected lap
- progress slider to move through the lap

# Animation Tab
- animated race positions for a selected lap
- play and pause controls
- frame slider for race progression

# Lap Table Tab
- filtered lap preview table
- lap-level details such as driver, lap time, compound, tyre life, team, and race position

## Tech Stack
- Python
- Streamlit
- FastF1
- Plotly
- Pandas
- NumPy

## Project Structure
f1-ai-race-dashboard/
├── app/
│   └── frontend/
│       └── main.py
├── src/
│   ├── ingestion/
│   │   └── load_session.py
│   └── visualization/
│       ├── race_overview.py
│       ├── track_map.py
│       ├── car_positions.py
│       ├── race_animation.py
│       └── team_colors.py
├── data/
├── README.md
└── requirements.txt

## How It Works

The app loads an F1 session using FastF1, pulls lap and position data, and uses that data to build visual components across different tabs.

### The workflow is simple:

- Select the year, Grand Prix, and session
- Click Load Race Data
- Explore the race through the Overview, Track View, Animation, and Lap Table tabs

## How to Run Locally

1. Clone the repository
git clone <https://github.com/Varma799/f1-ai-race-dashboard.git
cd f1-ai-race-dashboard

2. Create and activate a virtual environment
Mac or Linux:

python3 -m venv venv
source venv/bin/activate

Windows:

python -m venv venv
venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Run the app
streamlit run app/frontend/main.py

5. Open the local URL shown in the terminal

Usually:

http://localhost:8501

## Example Usage
Once the app is running:

- choose a year
- choose a Grand Prix
- choose a session
- click Load Race Data
- explore race KPIs in the Overview tab
- use Track View to inspect positions on a selected lap
- use Animation to watch cars move through the lap
- use Lap Table to inspect lap-level race data

## Screenshots
You can add screenshots here after saving them.

Suggested screenshots:

- Overview tab
- Track View tab
- Animation tab
- Lap Table tab


## Future Improvements
Some ideas for future versions:

- cleaner grid-start positioning for Lap 1 animation
- pit stop markers
- tyre strategy insights
- sector-level analysis
- driver comparison mode
- support for multiple races
- caching improvements for faster reloads

## Why I Built This

I built this project to practice turning real-world sports telemetry into an interactive dashboard. I wanted it to feel more like a usable analytics tool and less like a one-off script.

This project helped me work on:

- data ingestion
- interactive visualization
- time-based animation
- dashboard design
- organizing code into reusable components

## Author

GitHub: https://github.com/Varma799

