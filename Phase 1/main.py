from data_loader import load_dataset
from scenario_detection import detect_car_following, detect_lane_change, detect_cut_in
from window_extraction import extract_windows
import pandas as pd


DATASET = "us101_segment_sorted.csv"


def main():
   
    df = load_dataset(DATASET)
    
    car_following_df = detect_car_following(df)
    windows = extract_windows(car_following_df)
    windows_df = pd.DataFrame(windows)
    windows_df.to_csv("outputs/car_following_windows.csv", index=False)
    
    print("Results saved to outputs/car_following_windows.csv")
    
    print("*****************************************************************************************************************************")
    
    lane_change_df = detect_lane_change(df)
    lane_windows = extract_windows(lane_change_df)
    windows_df = pd.DataFrame(lane_windows)
    windows_df.to_csv("outputs/lane_change_windows.csv", index=False)
    print("Lane-change results saved to outputs/lane_change_windows.csv")
    
    print("*****************************************************************************************************************************")
    
    cut_in_df = detect_cut_in(df)
    cut_in_windows = extract_windows(cut_in_df)
    cut_in_df_windows = pd.DataFrame(cut_in_windows)
    cut_in_df_windows.to_csv("outputs/cut_in_windows.csv", index=False)
    print("Cut-in results saved to outputs/cut_in_windows.csv")
    
    


if __name__ == "__main__":
    main()