from pymavlink import mavutil

# Open .bin file using mavlink_connection
bin_file = mavutil.mavlink_connection("data/flight_log.bin")

# Track seen message types to filter out duplicates
msg_types = set()

while True:
    # Read messages matching the specified types
    msg = bin_file.recv_match(type=["GPS", "BARO", "BAT", "MSG", "MODE", "EV", "VIBE"])
    if msg is None:
        break

    if msg.get_type() not in msg_types:
        msg_types.add(msg.get_type())
        print(msg.to_dict())
