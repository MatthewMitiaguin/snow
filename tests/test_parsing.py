from bs4 import BeautifulSoup

from src.conditions_service import _parse_conditions
from src.resort_configs import RESORT_CONFIGS


NISEKO_HTML_FIXTURE = """
<table class="snow-depths-table__table">
  <tr>
    <th>Top:</th>
    <td><span class="snowht">210</span><span class="snowu">cm</span></td>
  </tr>
  <tr>
    <th>Bottom:</th>
    <td><span class="snowht">90</span><span class="snowu">cm</span></td>
  </tr>
  <tr>
    <th>New snow:</th>
    <td><span class="snowht">15</span><span class="snowu">cm</span></td>
  </tr>
  <tr>
    <th>Last snowfall:</th>
    <td>Yesterday</td>
  </tr>
</table>
"""


def test_parse_conditions_fields():
    soup = BeautifulSoup(NISEKO_HTML_FIXTURE, "html.parser")
    config = RESORT_CONFIGS["niseko"]
    report = _parse_conditions(soup, config, "niseko")

    assert report.resort == "Niseko Grand Hirafu"
    assert report.snow_depth_top_cm == "210 cm"
    assert report.snow_depth_base_cm == "90 cm"
    assert report.fresh_snow_cm == "15 cm"
    assert report.last_snowfall == "Yesterday"


def test_parse_conditions_missing_table():
    soup = BeautifulSoup("<html></html>", "html.parser")
    config = RESORT_CONFIGS["niseko"]
    report = _parse_conditions(soup, config, "niseko")

    assert report.resort == "Niseko Grand Hirafu"
    assert report.snow_depth_top_cm is None
    assert report.fresh_snow_cm is None


def test_parse_conditions_timestamp_set():
    soup = BeautifulSoup(NISEKO_HTML_FIXTURE, "html.parser")
    config = RESORT_CONFIGS["niseko"]
    report = _parse_conditions(soup, config, "niseko")

    assert report.timestamp is not None
    assert len(report.timestamp) > 0
