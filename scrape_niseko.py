import requests
from bs4 import BeautifulSoup
from datetime import datetime

def scrape_niseko():
    """Scrape current conditions from Niseko snow report page"""
    
    url = "https://www.snow-forecast.com/resorts/Niseko/6day/mid"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')
        
        print("Successfully fetched Niseko page")
        
        # Find the snow depths table
        table = soup.find('table', class_='snow-depths-table__table')
        
        if not table:
            print("Could not find snow data table")
            return None
        
        # Extract data from table rows
        data = {
            "resort": "Niseko Grand Hirafu",
            "timestamp": datetime.now().isoformat(),
        }
        
        rows = table.find_all('tr')
        for row in rows:
            th = row.find('th')
            td = row.find('td')
            
            if th and td:
                label = th.text.strip().rstrip(':')
                
                # Extract numeric values from spans with class "snowht"
                snow_value = td.find('span', class_='snowht')
                snow_unit = td.find('span', class_='snowu')
                
                if snow_value:
                    value = snow_value.text.strip()
                    unit = snow_unit.text.strip() if snow_unit else ''
                    data[label.lower().replace(' ', '_')] = f"{value} {unit}".strip()
                else:
                    # For non-numeric fields like "Last snowfall"
                    data[label.lower().replace(' ', '_')] = td.text.strip()
        
        return data
        
    except requests.RequestException as e:
        print(f"Error fetching data: {e}")
        return None

if __name__ == "__main__":
    print("Fetching Niseko snow conditions...\n")
    data = scrape_niseko()
    
    if data:
        print("\n--- NISEKO CONDITIONS ---")
        for key, value in data.items():
            print(f"{key}: {value}")