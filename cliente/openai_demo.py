#!/usr/bin/env python3
"""
Demonstração OpenAI + MCP Server
Usa sua API key para integrar com o servidor MCP
"""

import os
import openai
import requests
import json
import time
from typing import Dict, Any

# Configurar API key - usar variável de ambiente
# export OPENAI_API_KEY="sua-chave-aqui"
if not os.environ.get('OPENAI_API_KEY'):
    print("❌ ERRO: Variável de ambiente OPENAI_API_KEY não definida!")
    print("Por favor, defina: export OPENAI_API_KEY='sua-chave-aqui'")
    exit(1)

class OpenAIWithMCPDemo:
    """Demonstração de integração OpenAI + MCP Server"""
    
    def __init__(self):
        self.client = openai.OpenAI()
        self.mcp_server_url = "http://localhost:8080"
    
    def simulate_mcp_call(self, tool_name: str, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Simula chamada para servidor MCP (já que não está rodando)"""
        
        # Simular respostas baseadas na ferramenta
        if tool_name == "search_flights":
            return {
                "result": [
                    {"flight_id": "FL123", "price": 500.00, "airline": "TAM", "origin": "GRU", "destination": "GIG"},
                    {"flight_id": "FL456", "price": 620.00, "airline": "GOL", "origin": "GRU", "destination": "GIG"}
                ]
            }
        
        elif tool_name == "intelligent_flight_analysis":
            return {
                "result": {
                    "best_flight": "FL123",
                    "score": 9.2,
                    "reason": "Melhor custo-benefício",
                    "insights": [
                        "Voo FL123 oferece melhor valor",
                        "Horário matinal é mais conveniente",
                        "TAM tem melhor pontualidade"
                    ]
                }
            }
        
        elif tool_name == "create_booking":
            return {
                "result": {
                    "booking_id": "BKFL123",
                    "status": "confirmed",
                    "passenger": parameters.get("passenger_name", "Usuário"),
                    "flight_id": parameters.get("flight_id", "FL123")
                }
            }
        
        return {"error": "Ferramenta não encontrada"}
    
    def process_user_request(self, user_message: str) -> str:
        """Processa requisição do usuário usando OpenAI + MCP"""
        
        print(f"👤 Usuário: {user_message}")
        print("🤖 OpenAI analisando requisição...")
        
        # 1. Usar OpenAI para entender a intenção e escolher ferramenta
        system_prompt = """
        Você é um assistente de viagens que usa um servidor MCP.
        
        Ferramentas disponíveis:
        - search_flights(origin, destination, date): Buscar voos
        - intelligent_flight_analysis(origin, destination, date, budget, preferences): Análise inteligente
        - create_booking(flight_id, passenger_name, passenger_email): Criar reserva
        
        Analise a mensagem do usuário e responda APENAS com:
        1. Nome da ferramenta a usar
        2. Parâmetros em formato JSON
        
        Exemplo: search_flights|{"origin": "GRU", "destination": "GIG", "date": "2025-01-15"}
        """
        
        try:
            # Chamar OpenAI para análise
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200
            )
            
            ai_analysis = response.choices[0].message.content.strip()
            print(f"🧠 OpenAI escolheu: {ai_analysis}")
            
            # 2. Extrair ferramenta e parâmetros
            if "|" in ai_analysis:
                tool_name, params_str = ai_analysis.split("|", 1)
                tool_name = tool_name.strip()
                try:
                    parameters = json.loads(params_str.strip())
                except:
                    parameters = {}
            else:
                tool_name = ai_analysis
                parameters = {}
            
            print(f"🔧 Executando: {tool_name} com parâmetros: {parameters}")
            
            # 3. Simular chamada MCP
            mcp_result = self.simulate_mcp_call(tool_name, parameters)
            print(f"📊 Resultado MCP: {mcp_result}")
            
            # 4. Usar OpenAI para formatar resposta final
            format_prompt = f"""
            Formate esta resposta do servidor MCP de voos de forma amigável e profissional:
            
            Dados do MCP: {json.dumps(mcp_result, indent=2)}
            
            Use emojis, seja claro e forneça informações úteis para o usuário.
            """
            
            format_response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "user", "content": format_prompt}
                ],
                max_tokens=400
            )
            
            return format_response.choices[0].message.content
            
        except Exception as e:
            return f"❌ Erro na integração: {str(e)}"

def main():
    """Demonstração da integração OpenAI + MCP"""
    print("🤖 DEMONSTRAÇÃO: OPENAI + MCP SERVER")
    print("=" * 60)
    print()
    
    # Criar instância
    demo = OpenAIWithMCPDemo()
    
    print("✅ OpenAI API configurada")
    print("✅ Simulando servidor MCP")
    print()
    
    # Testar diferentes requisições
    test_requests = [
        "Quero buscar voos de São Paulo para o Rio de Janeiro em 15 de janeiro",
        "Faça uma análise inteligente dos voos disponíveis considerando orçamento de R$ 1000",
        "Reserve o voo FL123 para João Silva com email joao@email.com"
    ]
    
    for i, request in enumerate(test_requests, 1):
        print(f"📝 TESTE {i}:")
        print("-" * 40)
        
        response = demo.process_user_request(request)
        print(f"🤖 Resposta: {response}")
        print()
        print("=" * 60)
        print()
        
        # Pausa entre testes
        time.sleep(1)

if __name__ == "__main__":
    main()
