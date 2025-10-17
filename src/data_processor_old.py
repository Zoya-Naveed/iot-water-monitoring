import os

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FOLDER = os.path.join(PROJECT_DIR, "..", "data")  # points to iot-water-monitoring\data

if not os.path.exists(DATA_FOLDER):
    os.makedirs(DATA_FOLDER)


# Temporary storage for messages
messages = []

def save_to_csv(messages):
    """Save a list of message dictionaries to a timestamped CSV file"""
    if not messages:
        print("No messages to save.")
        return

    df = pd.DataFrame(messages)
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df.sort_values(by="timestamp", inplace=True)

    filename = f"water_usage_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    filepath = os.path.join(DATA_FOLDER, filename)
    df.to_csv(filepath, index=False)
    print(f"Saved {len(messages)} messages to {filepath}")

if __name__ == "__main__":
    # Example: Simulate receiving messages from the publisher
    import time
    from sensor_simulator import generate_water_data

    try:
        while True:
            msg = generate_water_data()
            messages.append(msg)
            print("Collected:", msg)
# save 1 message 
            if len(messages) >= 1:
             save_to_csv(messages)
             messages = []

            time.sleep(2)
    except KeyboardInterrupt:
        # Save any remaining messages when script is stopped
        save_to_csv(messages)
        print("Exiting data processor.")
