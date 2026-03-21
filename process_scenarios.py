from scenarios import SCENARIOS
from typing import Dict

def parse_scenarios(complete_scenario:Dict):
    return {
        "name": complete_scenario.get("name", ""),
        "given": complete_scenario.get("given", ""),
        "when": complete_scenario.get("when", ""),
        "do": complete_scenario.get("do", "-"),
        "then": complete_scenario.get("then", ""),
        "metrics_glossary": complete_scenario.get("metrics_glossary", "")
    }
