import numpy as np
import pandas as pd
import plotly.graph_objects as go

from src.visualization.team_colors import get_team_color


def get_race_animation(session, lap_number: int, num_frames: int = 20):
    laps = session.laps.copy()
    selected_lap_rows = laps[laps["LapNumber"] == lap_number].sort_values("Position")

    fastest_lap = session.laps.pick_fastest()
    track_data = fastest_lap.get_pos_data().copy()

    if track_data.empty or "X" not in track_data.columns or "Y" not in track_data.columns:
        fig = go.Figure()
        fig.update_layout(
            title="Track map data unavailable",
            template="plotly_dark",
            height=700,
        )
        return fig

    if selected_lap_rows.empty:
        fig = go.Figure()
        fig.update_layout(
            title=f"No lap data available for Lap {lap_number}",
            template="plotly_dark",
            height=700,
        )
        return fig

    leader_row = selected_lap_rows.iloc[0]

    try:
        leader_laps = session.laps.pick_drivers(leader_row["Driver"])
        leader_lap = leader_laps[leader_laps["LapNumber"] == lap_number]

        if leader_lap.empty:
            fig = go.Figure()
            fig.update_layout(
                title=f"No leader lap data available for Lap {lap_number}",
                template="plotly_dark",
                height=700,
            )
            return fig

        leader_pos_data = leader_lap.iloc[0].get_pos_data().copy()

        if (
            leader_pos_data.empty
            or "SessionTime" not in leader_pos_data.columns
            or "X" not in leader_pos_data.columns
            or "Y" not in leader_pos_data.columns
        ):
            fig = go.Figure()
            fig.update_layout(
                title=f"No telemetry window available for Lap {lap_number}",
                template="plotly_dark",
                height=700,
            )
            return fig

        leader_pos_data = leader_pos_data.sort_values("SessionTime").reset_index(drop=True)
        animation_start = leader_pos_data["SessionTime"].min()
        animation_end = leader_pos_data["SessionTime"].max()

    except Exception:
        fig = go.Figure()
        fig.update_layout(
            title=f"Unable to build animation for Lap {lap_number}",
            template="plotly_dark",
            height=700,
        )
        return fig

    lap_duration = (animation_end - animation_start).total_seconds()

    if lap_number == 1:
        all_start_times = []

        for _, row in selected_lap_rows.iterrows():
            driver = row["Driver"]

            try:
                driver_laps = session.laps.pick_drivers(driver)
                driver_lap = driver_laps[driver_laps["LapNumber"] == lap_number]

                if driver_lap.empty:
                    continue

                pos_data = driver_lap.iloc[0].get_pos_data().copy()

                if pos_data.empty or "SessionTime" not in pos_data.columns:
                    continue

                all_start_times.append(pos_data["SessionTime"].min())

            except Exception:
                continue

        if all_start_times:
            adjusted_start = min(all_start_times)
        else:
            adjusted_start = animation_start
    else:
        adjusted_start = animation_start + pd.to_timedelta(lap_duration * 0.05, unit="s")

    frame_times = pd.to_timedelta(
        np.linspace(
            adjusted_start.total_seconds(),
            animation_end.total_seconds(),
            num_frames,
        ),
        unit="s",
    )

    driver_position_data = {}

    for _, row in selected_lap_rows.iterrows():
        driver = row["Driver"]

        try:
            driver_laps = session.laps.pick_drivers(driver)
            if driver_laps.empty:
                continue

            all_driver_pos = []

            for _, lap_row in driver_laps.iterrows():
                try:
                    pos_data = lap_row.get_pos_data().copy()

                    if (
                        pos_data.empty
                        or "SessionTime" not in pos_data.columns
                        or "X" not in pos_data.columns
                        or "Y" not in pos_data.columns
                    ):
                        continue

                    pos_data = pos_data.sort_values("SessionTime").reset_index(drop=True)
                    all_driver_pos.append(pos_data[["SessionTime", "X", "Y"]])

                except Exception:
                    continue

            if not all_driver_pos:
                continue

            driver_pos_data = pd.concat(all_driver_pos, ignore_index=True)
            driver_pos_data = (
                driver_pos_data
                .sort_values("SessionTime")
                .drop_duplicates(subset=["SessionTime"])
                .reset_index(drop=True)
            )

            driver_pos_data = driver_pos_data[
                (driver_pos_data["SessionTime"] >= adjusted_start) &
                (driver_pos_data["SessionTime"] <= animation_end)
            ].reset_index(drop=True)

            if driver_pos_data.empty:
                continue

            driver_position_data[driver] = {
                "pos_data": driver_pos_data,
                "position": row["Position"],
                "team": row["Team"],
            }

        except Exception:
            continue

    if not driver_position_data:
        fig = go.Figure()
        fig.update_layout(
            title=f"No driver telemetry available for Lap {lap_number}",
            template="plotly_dark",
            height=700,
        )
        return fig

    frames = []

    for frame_idx, current_time in enumerate(frame_times):
        frame_traces = []

        frame_traces.append(
            go.Scatter(
                x=track_data["X"],
                y=track_data["Y"],
                mode="lines",
                name="Track",
                line=dict(width=4),
                showlegend=True,
            )
        )

        for driver, driver_info in driver_position_data.items():
            pos_data = driver_info["pos_data"]
            driver_position = driver_info["position"]
            team_color = get_team_color(driver_info["team"])

            if lap_number == 1 and frame_idx == 0:
                stagger = (driver_position - 1) * 35
                point = pd.Series({
                    "X": track_data.iloc[0]["X"],
                    "Y": track_data.iloc[0]["Y"] + stagger,
                })
            else:
                nearest_idx = (pos_data["SessionTime"] - current_time).abs().idxmin()
                point = pos_data.loc[nearest_idx]

            frame_traces.append(
                go.Scatter(
                    x=[point["X"]],
                    y=[point["Y"]],
                    mode="markers+text",
                    name=driver,
                    text=[driver],
                    textposition="top center",
                    marker=dict(size=12, color=team_color, line=dict(width=1, color="white")),
                    hovertemplate=(
                        f"Driver: {driver}<br>"
                        f"Team: {driver_info['team']}<br>"
                        f"Race Position: {driver_position}"
                        "<extra></extra>"
                    ),
                    showlegend=(frame_idx == 0),
                )
            )

        frames.append(go.Frame(data=frame_traces, name=str(frame_idx)))

    initial_data = frames[0].data

    fig = go.Figure(
        data=initial_data,
        frames=frames,
    )

    fig.update_layout(
        title=f"Race Positions for Lap {lap_number}",
        xaxis_title="X",
        yaxis_title="Y",
        template="plotly_dark",
        height=700,
        updatemenus=[
            {
                "type": "buttons",
                "direction": "left",
                "x": 0.02,
                "y": 1.12,
                "showactive": True,
                "buttons": [
                    {
                        "label": "Play",
                        "method": "animate",
                        "args": [
                            None,
                            {
                                "frame": {"duration": 300, "redraw": True},
                                "fromcurrent": True,
                                "transition": {"duration": 100},
                            },
                        ],
                    },
                    {
                        "label": "Pause",
                        "method": "animate",
                        "args": [
                            [None],
                            {
                                "frame": {"duration": 0, "redraw": False},
                                "mode": "immediate",
                                "transition": {"duration": 0},
                            },
                        ],
                    },
                ],
            }
        ],
        sliders=[
            {
                "x": 0.1,
                "y": 0,
                "len": 0.8,
                "currentvalue": {"prefix": "Frame: "},
                "steps": [
                    {
                        "label": str(i + 1),
                        "method": "animate",
                        "args": [
                            [str(i)],
                            {
                                "frame": {"duration": 300, "redraw": True},
                                "mode": "immediate",
                                "transition": {"duration": 100},
                            },
                        ],
                    }
                    for i in range(num_frames)
                ],
            }
        ],
    )

    fig.update_yaxes(scaleanchor="x", scaleratio=1)

    return fig