# from copernicusmarine import subset
# from datetime import datetime, timedelta
# import os
# import time
# from concurrent.futures import ThreadPoolExecutor, as_completed


# From Copernicus website 
# Import modules
import copernicusmarine
from pprint import pprint

# Dates from June 20 to June 23
# --- OG example - THIS WORKS ---
# date_range = "*/2021/06/*_2021062[0-3]*.nc"

# # Call the get function to save data
# get_result_monthlymean_july = copernicusmarine.get(
#     dataset_id = "cmems_mod_ibi_phy_my_0.083deg-3D_P1M-m",
#     filter = "*0701*0731*.nc",
#     no_directories = True,
#     output_directory = "/pscratch/sd/b/bundzis/External_data/Copernicus/Waves" 
# )

# pprint(f"List of saved files: {get_result_monthlymean_july}")


# --- OG example #2 - THIS WORKS ---
# # Define parameters to run the extraction
# dataset_id_yearly = "cmems_mod_med_phy-tem_my_4.2km_P1Y-m"

# # Define output storage parameters
# output_directory = "/pscratch/sd/b/bundzis/External_data/Copernicus/Waves"

# # Call the get function to save data
# get_result_annualmean = copernicusmarine.get(
#     dataset_id=dataset_id_yearly,
#     output_directory=output_directory,
#     no_directories=True)

# pprint(f"List of saved files: {get_result_annualmean}")


# # --- MY ATTEMPT(s) ---
# # This works for 1 month at a time
# # Define output storage parameters
# output_directory = "/pscratch/sd/b/bundzis/External_data/Copernicus/Waves"

# copernicusmarine.get(
#     dataset_id="cmems_mod_arc_wav_my_3km_PT1H-i",
#     filter="*2019/02/*",
#     output_directory=output_directory
# )


# Make a version that loops through years/months 
# Set the output directory (it does not overwrite itself so that's dope)
output_directory = "/pscratch/sd/b/bundzis/External_data/Copernicus/Waves"  

for year in range(2019, 2025):  # 2025 is exclusive, so this covers 2019–2024
    for month in range(1, 13):
        month_str = f"{month:02d}"
        filter_str = f"*{year}/{month_str}/*"
        
        print(f"Downloading data for {year}-{month_str}...")
        
        copernicusmarine.get(
            dataset_id="cmems_mod_arc_wav_my_3km_PT1H-i",
            filter=filter_str,
            output_directory=output_directory
        )







# date_range = "*/2021/06/*_2021062[0-3]*.nc"

# # Call the get function to save data
# get_result_monthlymean_july = copernicusmarine.get(
#     dataset_id = "cmems_mod_arc_wav_my_3km_PT1H-i",
#     filter = "*0701*0731*.nc",
#     no_directories = True,
#     output_directory = "/pscratch/sd/b/bundzis/External_data/Copernicus/Waves" 
# )

# pprint(f"List of saved files: {get_result_monthlymean_july}")




# Dates from June 20 to June 23
#date_range = "*/2019/*_2019/12/31*.nc"
#date_range = "*/2019/01/*_201901[0-31]*.nc"

# # Call the get function to save data
# get_result_daily = copernicusmarine.get(
#     dataset_id=dataset_id_daily,
#     output_directory=output_directory,
#     filter=date_range)

# pprint(f"List of saved files: {get_result_daily}")



# # New from ChatGPT
# from motuclient import MotuClient  # or similar package name

# client = MotuClient(
#     endpoint="https://my.cmems‑endpoint",  # actual endpoint URL
#     service_id="ARCTIC_MULTIYEAR_WAV_002_013",
#     user="your_username",
#     password="your_password"
# )

# client.download(
#     product_id="cmems_mod_arc_wav_my_3km_PT1H-i",
#     variable=["significant_wave_height", "mean_wave_direction"],
#     date_min="2024-01-01 00:00:00",
#     date_max="2024-01-31 23:59:59",
#     longitude_min=-60, latitude_min=65,
#     longitude_max=-20, latitude_max=80,
#     out_dir="./downloads",
#     out_name="arctic_jan2024.nc"
# )




# OLD copied from sea ice download

# # -------- CONFIG --------
# # Model Output
# dataset_id = "cmems_mod_arc_wav_my_3km_PT1H-i"
# variables = [
#     "SIC", "SIT", "VHM0", "VHM0_WW",
#     "VMDR", "VMDR_WW", "VPED", "VSDX",
#     "VSDY", "VTM10",
#     "VTPK"
# ]
# lat_min, lat_max = 68, 73
# lon_min, lon_max = -156, -137
# output_directory = "/pscratch/sd/b/bundzis/External_data/Copernicus/Waves"
# #os.makedirs(output_directory, exist_ok=True)

# # -------- TIME CHUNKS --------
# def generate_month_ranges(start, end):
#     current = start
#     while current <= end:
#         next_month = (current.replace(day=28) + timedelta(days=4)).replace(day=1)
#         yield current, min(next_month, end)
#         current = next_month

# # -------- DOWNLOAD FUNCTION --------
# def download_month(start_date, end_date):
#     out_file = f"copernicus_wave_{start_date.strftime('%Y_%m')}.nc"
#     out_path = os.path.join(output_directory, out_file)

#     if os.path.exists(out_path):
#         return f"✅ Already exists: {out_file}"

#     attempt = 0
#     while attempt < 3:
#         try:
#             subset(
#                 dataset_id=dataset_id,
#                 variables=variables,
#                 # minimum_longitude=lon_min,
#                 # maximum_longitude=lon_max,
#                 # minimum_latitude=lat_min,
#                 # maximum_latitude=lat_max,
#                 start_datetime=start_date.strftime('%Y-%m-%dT00:00:00'),
#                 end_datetime=end_date.strftime('%Y-%m-%dT00:00:00'), # see if this prevents duplicate times if set to 23 hours, otherwise set back to 0
#                 output_filename=out_file,
#                 output_directory=output_directory
#             )
#             return f"✅ Downloaded: {out_file}"
#         except Exception as e:
#             attempt += 1
#             wait_time = 60 * attempt
#             print(f"⚠️ Attempt {attempt} failed for {out_file}: {e}")
#             print(f"⏳ Retrying in {wait_time} seconds...")
#             time.sleep(wait_time)
#     return f"❌ Failed after 3 attempts: {out_file}"

# # -------- MAIN EXECUTION --------
# if __name__ == "__main__":
#     start = datetime(2019, 8, 1)
#     end   = datetime(2024, 12, 31)

#     month_ranges = list(generate_month_ranges(start, end))

#     max_threads = 2  # Be respectful to the CMEMS servers
#     with ThreadPoolExecutor(max_workers=max_threads) as executor:
#         futures = [executor.submit(download_month, start, end) for start, end in month_ranges]

#         for future in as_completed(futures):
#             print(future.result())

