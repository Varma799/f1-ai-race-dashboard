import fastf1


def load_race_session(year: int, grand_prix: str, session_type: str = "R"):
    fastf1.Cache.enable_cache("data/raw")
    session = fastf1.get_session(year, grand_prix, session_type)
    session.load()
    return session


if __name__ == "__main__":
    session = load_race_session(2024, "Bahrain", "R")
    print("Session loaded successfully")
    print("Drivers:", session.drivers)
    print("Total laps:", len(session.laps))