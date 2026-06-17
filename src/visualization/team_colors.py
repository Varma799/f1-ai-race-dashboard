def get_team_color(team_name: str) -> str:
    team_colors = {
        "Red Bull Racing": "#3671C6",
        "Ferrari": "#E80020",
        "Mercedes": "#27F4D2",
        "McLaren": "#FF8000",
        "Aston Martin": "#229971",
        "Alpine": "#FF87BC",
        "RB": "#6692FF",
        "Williams": "#64C4FF",
        "Kick Sauber": "#52E252",
        "Haas F1 Team": "#B6BABD",
        "Haas": "#B6BABD",
    }
    return team_colors.get(team_name, "#808080")