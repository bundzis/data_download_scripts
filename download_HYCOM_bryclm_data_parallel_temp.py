############################# Download HYCOM bryclm Data ###############################
# The purpose of this script is to download HYCOM data in parallelelelel ish using 
# fancy code created by ChatGPT and Dylan Schlichting.
#
# Notes:
# - 
########################################################################################


# Load in the packages
import requests
from datetime import datetime, timedelta
import time
import os
from concurrent.futures import ThreadPoolExecutor
import sys

# Define some functions 
def extract_ymd(filename):
    parts = filename.split('_')  # ['hycom', 'ice', '2019', '08', '01.nc']
    year = int(parts[2])
    month = int(parts[3])
    day = int(parts[4].split('.')[0])  # remove '.nc'
    return year, month, day

# Make the directory to put the data in 
output_dir = "/pscratch/sd/b/bundzis/External_data/HYCOM_data/bryclm_data/Temp"
#os.makedirs(output_dir, exist_ok=True) # Uncomment if you need to make the directory again

# Define the variables we want from HYCOM
variables = ['water_temp_bottom', 'water_temp'] 
   # 'surf_el', 'salinity_bottom', 'surf_el', 'water_temp_bottom', 'water_u_bottom',
   # 'water_v_bottom'] #, 'salinity', 'water_temp', 'water_u', 'water_v']

# Set the spatial bounds 
north, south = 73, 68
west, east = 204, 223


# Define a function to download a year at a time (I think...)
def download_year(year, start_month=1, start_day=1, end_month=12, end_day=31):
    #base_url = f"https://tds.hycom.org/thredds/ncss/GLBy0.08/expt_93.0/ice/{year}" # ice data 
    base_url = f"https://tds.hycom.org/thredds/ncss/GLBy0.08/expt_93.0" #data/hindcast/{year}" # water column data 
    start_date = datetime(year, start_month, start_day)
    end_date = datetime(year, end_month, end_day)

    current_date = start_date
    while current_date <= end_date:
        next_date = current_date + timedelta(days=1)

        params = {
            'var': variables,
            'north': north,
            'south': south,
            'west': west,
            'east': east,
            'time_start': current_date.strftime('%Y-%m-%dT00:00:00Z'),
            'time_end': current_date.strftime('%Y-%m-%dT21:00:00Z'), # Changed to be hour 21 of the same day to prevent overlapping time 
            'accept': 'netcdf4'
        }

        output_filename = f"hycom_temp_{current_date.strftime('%Y_%m_%d')}.nc"
        output_path = os.path.join(output_dir, output_filename)

        if os.path.exists(output_path):
            print(f"⏩ {output_filename} already exists. Skipping.")
            current_date = next_date
            continue

        print(f"📡 Downloading data for {current_date.strftime('%Y-%m-%d')}...")
        start_time = time.time()

        try:
            response = requests.get(base_url, params=params, timeout=300)
            if response.status_code == 200 and len(response.content) > 1000:
                with open(output_path, 'wb') as f:
                    f.write(response.content)
                elapsed = time.time() - start_time
                yyyy, mm, dd = extract_ymd(output_filename)
                print(f"✅ Saved {output_filename} (Year: {yyyy}, Month: {mm}, Day: {dd}) in {elapsed:.2f} seconds")
            else:
                print(f"❌ Failed for {current_date.strftime('%Y-%m-%d')}: {response.status_code}")
                print("Response:", response.text[:300])
        except Exception as e:
            print(f"💥 Error downloading {current_date.strftime('%Y-%m-%d')}: {e}")

        current_date = next_date

if __name__ == "__main__":
    # Manual 
    #years_to_download = [2019, 2020] # 2019, 2020, 2021, 2022, 2023, 2024]  # Example years

    # Fancy way to get bash from years
    if len(sys.argv) < 2:
        print("❌ Please provide one or more years as command-line arguments.")
        sys.exit(1)

    years_to_download = [int(arg) for arg in sys.argv[1:]]
    print(f"📅 Years requested: {years_to_download}")

    with ThreadPoolExecutor(max_workers=len(years_to_download)) as executor:
        futures = [executor.submit(download_year, year) for year in years_to_download]

        # Optionally wait for all to finish and handle exceptions here
        for future in futures:
            try:
                future.result()  # Raises exceptions if any occurred
            except Exception as e:
                print(f"Thread raised an exception: {e}")