import plotly.graph_objects as go
from src.visualization.team_colors import get_team_color

def get_car_positions_plot(session, lap_number: int, progress: float = 0.5):
    laps = session.laps.copy()
    lap_data = laps[laps["LapNumber"] == lap_number].sort_values("Position")

    fig = go.Figure()

    fastest_lap = session.laps.pick_fastest()
    track_data = fastest_lap.get_pos_data().copy()

    fig.add_trace(
        go.Scatter(
            x=track_data["X"],
            y=track_data["Y"],
            mode="lines",
            name="Track",
            line=dict(width=4)
        )
    )

    for _, row in lap_data.iterrows():
        driver = row["Driver"]
        driver_lap = session.laps.pick_drivers(driver)
        driver_lap = driver_lap[driver_lap["LapNumber"] == lap_number]

        if driver_lap.empty:
            continue

        try:
            pos_data = driver_lap.iloc[0].get_pos_data()
            if pos_data.empty:
                continue

            idx = int(progress * (len(pos_data) - 1))
            point = pos_data.iloc[idx]
            team_color = get_team_color(row["Team"])

            fig.add_trace(
                go.Scatter(
                    x=[point["X"]],
                    y=[point["Y"]],
                    mode="markers",
                    marker=dict(size=10, color=team_color, line=dict(width=1, color="white")),
                    hovertemplate=f"Driver: {driver}<br>Team: {row['Team']}<br>Race Position: {row['Position']}<extra></extra>"
                )
            )
        except Exception:
            continue

    fig.update_layout(
        title=f"Car Positions for Lap {lap_number}",
        xaxis_title="X",
        yaxis_title="Y",
        template="plotly_white",
        height=700
    )

    fig.update_yaxes(scaleanchor="x", scaleratio=1)

    return fig