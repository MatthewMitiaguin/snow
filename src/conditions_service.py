import requests
from bs4 import BeautifulSoup
from datetime import datetime

from .types import ConditionsReport
from .resort_configs import RESORT_CONFIGS


def _safe_text(tag) -> str:
    return tag.text.strip() if tag else ""


def _parse_conditions(soup: BeautifulSoup, config: dict, resort_name: str) -> ConditionsReport:
    report = ConditionsReport(
        resort=config["name"],
        timestamp=datetime.now().isoformat(),
    )

    table = soup.find("table", class_=config["table_class"])
    if not table:
        return report

    field_map: dict[str, str] = config["field_map"]

    for row in table.find_all("tr"):
        th = row.find("th")
        td = row.find("td")
        if not (th and td):
            continue

        label = th.text.strip().rstrip(":").lower()
        report_field = field_map.get(label)
        if not report_field:
            continue

        snow_value = td.find("span", class_="snowht")
        snow_unit = td.find("span", class_="snowu")

        if snow_value:
            value = snow_value.text.strip()
            unit = _safe_text(snow_unit)
            setattr(report, report_field, f"{value} {unit}".strip())
        else:
            setattr(report, report_field, td.text.strip())

    return report


class ResortService:
    def __init__(self, resort_name: str):
        if resort_name not in RESORT_CONFIGS:
            raise ValueError(f"Unknown resort '{resort_name}'. Available: {list(RESORT_CONFIGS)}")
        self.config = RESORT_CONFIGS[resort_name]
        self.resort_name = resort_name
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": "ski-conditions-aggregator/1.0"})

    def get_conditions(self) -> ConditionsReport:
        try:
            response = self.session.get(self.config["url"], timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, "html.parser")
            return _parse_conditions(soup, self.config, self.resort_name)
        except requests.RequestException as e:
            raise RuntimeError(f"Failed to fetch conditions for {self.resort_name}: {e}") from e
