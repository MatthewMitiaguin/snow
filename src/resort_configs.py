RESORT_CONFIGS = {
    "niseko": {
        "name": "Niseko Grand Hirafu",
        "url": "https://www.snow-forecast.com/resorts/Niseko/6day/mid",
        "table_class": "snow-depths-table__table",
        "field_map": {
            "top snow depth": "snow_depth_top_cm",
            "bottom snow depth": "snow_depth_base_cm",
            "fresh snowfall depth": "fresh_snow_cm",
            "last snowfall": "last_snowfall",
        },
        "coordinates": (42.804, 140.687),
    },
    # Phase 2 — add these before end of March 2026
    # "hakuba": {
    #     "name": "Hakuba Valley",
    #     "url": "https://www.snow-forecast.com/resorts/Hakuba/6day/mid",
    #     "table_class": "snow-depths-table__table",
    #     "field_map": { ... },
    #     "coordinates": (36.698, 137.860),
    # },
    # "rusutsu": { ... },
    # "furano": { ... },
}
