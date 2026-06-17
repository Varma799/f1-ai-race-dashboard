import streamlit as st
from src.visualization.car_positions import get_car_positions_plot
from src.visualization.track_map import get_track_map
from src.visualization.race_animation import get_race_animation
from src.ingestion.load_session import load_race_session
from src.visualization.race_overview import get_latest_driver_positions

st.set_page_config(page_title="F1 AI Race Strategy Dashboard", layout="wide")

st.title("F1 AI Race Strategy Dashboard")
st.write("Local V1: Race session loader and lap data viewer")

if "race_loaded" not in st.session_state:
    st.session_state.race_loaded = False

year = st.selectbox("Select Year", [2024])
grand_prix = st.selectbox("Select Grand Prix", ["Bahrain"])
session_type = st.selectbox("Select Session", ["R"])

if st.button("Load Race Data"):
    st.session_state.race_loaded = True

if st.session_state.race_loaded:
    with st.spinner("Loading race data..."):
        session = load_race_session(year, grand_prix, session_type)
        laps = session.laps.copy()
        tab1, tab2, tab3, tab4 = st.tabs(["Overview", "Track View", "Animation", "Lap Table"])

    with tab1:
        st.success("Race data loaded successfully")
        
        winner_row = session.results.iloc[0]
        winner_name = winner_row["Abbreviation"] if "Abbreviation" in session.results.columns and winner_row["Abbreviation"] else winner_row["FullName"]

        fastest_lap = session.laps.pick_fastest()
        fastest_driver = fastest_lap["Driver"] if "Driver" in fastest_lap.index else "N/A"

        total_drivers = len(session.drivers)
        total_race_laps = int(laps["LapNumber"].max())

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Winner", winner_name)
        col2.metric("Fastest Lap Driver", fastest_driver)
        col3.metric("Total Drivers", total_drivers)
        col4.metric("Total Race Laps", total_race_laps)
        
        st.subheader("Session Info")
        st.write(f"Event: {session.event['EventName']}")
        st.write(f"Session: {session.name}")
        st.write(f"Drivers: {len(session.drivers)}")
        st.write(f"Total laps rows: {len(laps)}")

        st.subheader("Current Driver Positions")
        latest_positions = get_latest_driver_positions(session)
        st.dataframe(latest_positions, width="stretch")

    with tab2:
        st.subheader("Track Map")
        track_fig = get_track_map(session)
        st.plotly_chart(track_fig, width="stretch", key="track_map_chart")

        st.subheader("Car Positions on Track")

        selected_track_lap = st.slider(
            "Select Lap for Track Positions",
            min_value=1,
            max_value=int(laps["LapNumber"].max()),
            value=1,
            key="track_lap_slider"
        )

        lap_progress = st.slider(
            "Select Progress Through Lap",
            min_value=0.0,
            max_value=1.0,
            value=0.5,
            step=0.05,
            key="lap_progress_slider"
        )

        car_positions_fig = get_car_positions_plot(session, selected_track_lap, lap_progress)
        st.plotly_chart(
            car_positions_fig,
            width="stretch",
            key=f"car_positions_chart_{selected_track_lap}_{lap_progress}"
        )

    with tab3:
        st.subheader("Animated Race View")

        selected_animation_lap = st.slider(
            "Select Lap for Animation",
            min_value=1,
            max_value=int(laps["LapNumber"].max()),
            value=1,
            key="animation_lap_slider"
        )

        animation_frames = st.slider(
            "Select Number of Animation Frames",
            min_value=10,
            max_value=50,
            value=20,
            step=5,
            key="animation_frames_slider"
        )

        animation_fig = get_race_animation(session, selected_animation_lap, animation_frames)
        st.plotly_chart(
            animation_fig,
            width="stretch",
            key=f"race_animation_chart_{selected_animation_lap}_{animation_frames}"
        )

    with tab4:
        st.subheader("Lap Data Preview")

        columns_to_show = [
            "Driver",
            "LapNumber",
            "LapTime",
            "Compound",
            "TyreLife",
            "Team",
            "Position"
        ]

        available_columns = [col for col in columns_to_show if col in laps.columns]

        selected_lap_preview = st.slider(
            "Select Lap for Table Preview",
            min_value=1,
            max_value=int(laps["LapNumber"].max()),
            value=1,
            key="lap_preview_slider"
        )

        preview_laps = laps[laps["LapNumber"] == selected_lap_preview].sort_values("Position")
        st.dataframe(preview_laps[available_columns], width="stretch")
        