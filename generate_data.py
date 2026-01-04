# import json
# import random
# import time
# from datetime import datetime
# import os

# os.makedirs("patient_stream", exist_ok=True)

# while True:
#     data = {
#         "patient_id": "P001",
#         "heart_rate": random.randint(60, 130),
#         "temperature": round(random.uniform(36.0, 39.0), 1),
#         "spo2": random.randint(90, 100),
#         "timestamp": datetime.now().isoformat()
#     }

#     filename = f"patient_stream/data_{int(time.time())}.json"
#     with open(filename, "w") as f:
#         json.dump(data, f)

#     time.sleep(2)

# update 3

import json
import random
import time
from datetime import datetime
import os

os.makedirs("patient_stream", exist_ok=True)

# Mapping tetap: 1 room = 1 pasien
rooms = {
    "ICU_1": "P001",
    "ICU_2": "P002",
    "ICU_3": "P003",
    "ICU_4": "P004",
    "ICU_5": "P005",
    "ICU_6": "P006",
    "ICU_7": "P007",
    "ICU_8": "P008",
}

while True:
    events = []

    for room_id, patient_id in rooms.items():
        data = {
            "room_id": room_id,
            "patient_id": patient_id,
            "heart_rate": random.randint(60, 130),
            "temperature": round(random.uniform(36.0, 39.0), 1),
            "spo2": random.randint(90, 100),
            "timestamp": datetime.now().isoformat()
        }
        events.append(data)

    filename = f"patient_stream/data_{int(time.time())}.json"
    with open(filename, "w") as f:
        json.dump(events, f)

    time.sleep(5)