import pandas as pd
from typing import List, Dict
from prompt import build_prompt

from langchain_community.chat_models.ollama import ChatOllama

from process_scenarios import parse_scenarios

llm = ChatOllama(
    model="qwen3:14b",
    base_url= 'http://localhost:11434',
    temperature=0.5
)

def run_scenarios(SCENARIOS: List[Dict]) -> pd.DataFrame:
    """
    Processa cenários e retorna DataFrame estruturado.
    """
    results_data = []
    
    for s in SCENARIOS:
        name = s["name"]
        parsed_scenario = parse_scenarios(s)

        prompt = build_prompt(parsed_scenario)
        response = llm.invoke(prompt).content
        
        # Extrai métricas se aplicável
        row = {
            "scenario_name": name,
            "given": s.get("given", ""),
            "when": s.get("when", ""),
            "do": s.get("do", ""),
            "then": s.get("then", ""),
            "llm_response": response,
            "response_length": len(response),
            "timestamp": pd.Timestamp.now(),
            # Adicione outros campos relevantes
        }
            
        results_data.append(row)
    
    return pd.DataFrame(results_data)