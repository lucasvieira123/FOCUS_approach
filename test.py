from run_scenarios import run_scenarios
from scenarios import SCENARIOS

df = run_scenarios(SCENARIOS)

df.to_csv('results.csv')