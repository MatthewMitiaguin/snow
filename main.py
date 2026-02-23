from src.conditions_service import ResortService

if __name__ == "__main__":
    service = ResortService("niseko")

    print("Fetching Niseko snow conditions...\n")
    report = service.get_conditions()

    print(f"--- {report.resort.upper()} CONDITIONS ---")
    print(f"Timestamp:        {report.timestamp}")
    print(f"Snow depth (top): {report.snow_depth_top_cm}")
    print(f"Snow depth (base):{report.snow_depth_base_cm}")
    print(f"Fresh snow:       {report.fresh_snow_cm}")
    print(f"Last snowfall:    {report.last_snowfall}")
