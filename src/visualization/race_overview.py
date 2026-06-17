import pandas as pd


def get_latest_driver_positions(session):
    laps = session.laps.copy()

    laps = laps.dropna(subset=["LapNumber", "Position", "Driver"])
    laps = laps.sort_values(["LapNumber", "Position"])

    latest_lap = laps["LapNumber"].max()
    latest_positions = laps[laps["LapNumber"] == latest_lap].copy()

    columns = ["Driver", "Team", "LapNumber", "Position", "Compound", "TyreLife", "LapTime"]
    available_columns = [col for col in columns if col in latest_positions.columns]

    return latest_positions[available_columns].sort_values("Position")