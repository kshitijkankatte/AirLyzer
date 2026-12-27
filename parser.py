# parser to convert bin file to .csv file for each message type
import os

import pandas as pd
from pymavlink import mavutil

# opening .bin file
bin_file = mavutil.mavlink_connection("data/flight_log.bin")

# creating dict
message = {"GPS": [], "BARO": [], "BAT": [], "MODE": [], "VIBE": []}

while True:
    msg = bin_file.recv_match(type=list(message.keys()))

    if msg is None:
        break

    msg_type = msg.get_type()

    message[msg_type].append(msg.to_dict())

path = "data/parsed/"
os.makedirs(path, exist_ok=True)

for key, values in message.items():
    df = pd.DataFrame(data=values)
    df.to_csv(f"{path}{key.lower()}.csv", index=False)
