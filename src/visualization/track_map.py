import plotly.graph_objects as go


def get_track_map(session):
    fastest_lap = session.laps.pick_fastest()
    pos_data = fastest_lap.get_pos_data().copy()

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=pos_data["X"],
            y=pos_data["Y"],
            mode="lines",
            name="Track",
            line=dict(width=4)
        )
    )

    fig.update_layout(
        title="Track Map",
        xaxis_title="X",
        yaxis_title="Y",
        template="plotly_white",
        width=900,
        height=700
    )

    fig.update_yaxes(scaleanchor="x", scaleratio=1)

    return fig