import streamlit as st
import pandas as pd
import base64

# Function to read championship data from CSV file
def read_championship_data(file_path):
    try:
        return pd.read_csv(file_path)
    except FileNotFoundError:
        st.error(f"File '{file_path}' not found.")
        return pd.DataFrame()

# Function to read player data from CSV file
def read_player_data(file_path):
    try:
        return pd.read_csv(file_path)
    except FileNotFoundError:
        st.error(f"File '{file_path}' not found.")
        return pd.DataFrame()

# Function to view championship details
def view_championship_details(sport, category, year, cricket_data, basketball_data):
    data = cricket_data if sport == "Cricket" else basketball_data
    if not data.empty and year in data['Year'].values:
        details = data[(data['Year'] == year) & (data['Category'] == category)]
        if not details.empty:
            winner = details.iloc[0]['Winner']
            runner_up = details.iloc[0]['Runner-up']
            st.info(f"🏆 Winner: {winner}")
            st.info(f"🥈 Runner-up: {runner_up}")
        else:
            st.warning(f"No data for {category} {sport} in {year}.")
    else:
        st.warning(f"No data for {category} {sport} in {year}.")

# Function to search player details
def search_player(player_name, player_data):
    if player_data.empty:
        st.error("Player data not loaded.")
        return
    
    player_info = player_data[player_data['Player Name'].str.lower() == player_name.lower()]
    if not player_info.empty:
        st.success(f"🔍 Player details for {player_name}:")
        st.dataframe(player_info)
    else:
        st.warning(f"Player '{player_name}' not found.")

# Function to display image from base64
def display_base64_image(base64_string, alt_text="Image"):
    img_html = f'<img src="data:image/png;base64,{base64_string}" width="300"/>'
    st.markdown(img_html, unsafe_allow_html=True)

# Load image properly
def get_base64_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode()

# Main function
def main():
    # Load data
    cricket_data = read_championship_data("cricket_championship_data.csv")
    basketball_data = read_championship_data("basketball_championship_data.csv")
    player_data = read_player_data("player_data.csv")

    # Display Title and Image
    st.title("🏆 Championship History Tracker")
    
    # Load and display base64 image properly
    try:
        base64_image = get_base64_image("championship_logo.png")
        display_base64_image(base64_image)
    except FileNotFoundError:
        st.warning("Logo image not found.")

    # Select sport, category, and year
    sport = st.selectbox("Select Sport", ["Cricket", "Basketball"])
    category = st.selectbox("Select Category", ["Men", "Women"])
    year = st.number_input("Enter Year", min_value=1900, max_value=2100, step=1, format="%d")
    
    if st.button("View Championship Details"):
        view_championship_details(sport, category, year, cricket_data, basketball_data)

    # Search player details
    player_name = st.text_input("Enter Player Name")
    if st.button("Search Player"):
        search_player(player_name, player_data)

if __name__ == "__main__":
    main()
