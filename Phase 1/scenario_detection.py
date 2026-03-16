import pandas as pd

def detect_car_following(df):
    print("Detecting car-following scenarios...")

    car_following = df[
        (df["Preceding"] != 0) &
        (df["Space_Headway"] > 0) &
        (df["Space_Headway"] < 30)
    ]
    print("Car-following rows detected:", len(car_following))
    return car_following


def detect_lane_change(df):
    print("Detecting lane-change scenarios...")

    lane_change_rows = []

    grouped = df.groupby("Vehicle_ID")

    for vehicle_id, vehicle_data in grouped:
        vehicle_data = vehicle_data.sort_values("Frame_ID")
        previous_lane = None
        for idx, row in vehicle_data.iterrows():
            current_lane = row["Lane_ID"]
            if previous_lane is not None and current_lane != previous_lane:
                lane_change_rows.append(row)
            previous_lane = current_lane

    lane_change_df = pd.DataFrame(lane_change_rows)

    print("Lane-change rows detected:", len(lane_change_df))
    return lane_change_df


def detect_cut_in(df):
    print("Detecting cut-in scenarios...")

    cut_in_rows = []

    grouped = df.groupby("Vehicle_ID")

    for vehicle_id, vehicle_data in grouped:
        vehicle_data = vehicle_data.sort_values("Frame_ID")
        previous_preceding = None

        for idx, row in vehicle_data.iterrows():
            current_preceding = row["Preceding"]
            if previous_preceding is not None and current_preceding != 0:
                if current_preceding != previous_preceding:
                    cut_in_rows.append(row)
            previous_preceding = current_preceding

    cut_in_df = pd.DataFrame(cut_in_rows)

    print("Cut-in rows detected:", len(cut_in_df))
    return cut_in_df