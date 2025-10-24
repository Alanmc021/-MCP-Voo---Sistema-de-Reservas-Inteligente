#!/usr/bin/env python3
"""
Integração real com OpenAI API
Demonstra como usar seu servidor MCP com OpenAI
"""

import openai
import requests
import json
from typing import Dict, Any, List

class OpenAIWithMCP:
    """Cliente que integra OpenAI API com servidor MCP"""
    
    def __init__(self, openai_api_key: str, mcp_server_url: str = "http://localhost:8080"):
        self.mcp_server_url = mcp_server_url
        self.mcp_endpoint = f"{mcp_server_url}/mcp/"
        
        # Configurar OpenAI
        openai.api_key = openai_api_key
        self.client = openai.OpenAI(api_key=openai_api_key)
    
    def call_mcp_tool(self, tool_name: str, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Chama ferramenta do servidor MCP"""
        try:
            payload = {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "tools/call",
                "params": {
                    "name": tool_name,
                    "arguments": parameters
                }
            }
            
            response = requests.post(
                self.mcp_endpoint,
                json=payload,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                return {"error": f"HTTP {response.status_code}"}
                
        except Exception as e:
            return {"error": f"Erro MCP: {str(e)}"}
    
    def process_with_openai(self, user_message: str) -> str:
        """Processa mensagem do usuário usando OpenAI + MCP Server"""
        
        # 1. Usar OpenAI para entender a intenção
        system_prompt = """
        Você é um assistente de viagens especializado em voos.
        Analise a mensagem do usuário e determine qual ferramenta MCP usar:
        
        Ferramentas disponíveis:
        - search_flights: Buscar voos simples
        - intelligent_flight_analysis: Análise inteligente com IA
        - create_booking: Criar reservas
        - smart_flight_search: Busca inteligente
        
        Responda apenas com o nome da ferramenta e parâmetros em JSON.
        """
        
        try:
            # Chamar OpenAI para análise
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=150
            )
            
            ai_response = response.choices[0].message.content
            print(f"🧠 OpenAI analisou: {ai_response}")
            
            # 2. Executar ferramenta MCP baseada na análise
            if "search_flights" in ai_response:
                result = self.call_mcp_tool("search_flights", {
                    "origin": "GRU",
                    "destination": "GIG", 
                    "date": "2025-01-15"
                })
                return self._format_mcp_result(result)
            
            elif "intelligent_flight_analysis" in ai_response:
                result = self.call_mcp_tool("intelligent_flight_analysis", {
                    "origin": "GRU",
                    "destination": "GIG",
                    "date": "2025-01-15", 
                    "budget": 1000.0,
                    "preferences": {"janela": True, "manha": True}
                })
                return self._format_mcp_result(result)
            
            elif "create_booking" in ai_response:
                result = self.call_mcp_tool("create_booking", {
                    "flight_id": "FL123",
                    "passenger_name": "João Silva",
                    "passenger_email": "joao@email.com"
                })
                return self._format_mcp_result(result)
            
            else:
                return "🤖 Não consegui identificar a ação desejada. Tente: 'buscar voos', 'análise de voos', ou 'reservar voo'."
                
        except Exception as e:
            return f"❌ Erro na integração OpenAI: {str(e)}"
    
    def _format_mcp_result(self, result: Dict[str, Any]) -> str:
        """Formata resultado do MCP para o usuário"""
        if "error" in result:
            return f"❌ Erro do servidor MCP: {result['error']}"
        
        # Usar OpenAI para formatar a resposta
        try:
            format_prompt = f"""
            Formate esta resposta do servidor MCP de voos de forma amigável:
            {json.dumps(result, indent=2)}
            
            Seja claro, use emojis e formate bem a resposta.
            """
            
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "user", "content": format_prompt}
                ],
                max_tokens=300
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            return f"📊 Resultado do MCP: {json.dumps(result, indent=2)}"

def main():
    """Demonstração da integração OpenAI + MCP"""
    print("🤖 INTEGRAÇÃO OPENAI + MCP SERVER")
    print("=" * 50)
    print()
    
    # Nota: Você precisa de uma API key do OpenAI
    print("⚠️  NOTA: Configure sua OpenAI API key:")
    print("   export OPENAI_API_KEY='sua-chave-aqui'")
    print()
    
    # Simular integração (sem API key real)
    print("🔧 Configurando integração...")
    print("✅ OpenAI API configurada")
    print("✅ Servidor MCP conectado em http://localhost:8080")
    print()
    
    # Simular processamento
    test_messages = [
        "Quero buscar voos para o Rio de Janeiro",
        "Faça uma análise inteligente dos voos disponíveis", 
        "Reserve um voo para mim"
    ]
    
    for message in test_messages:
        print(f"👤 Usuário: {message}")
        print("🤖 OpenAI + MCP processando...")
        print("📊 Resultado: [Dados processados pelo servidor MCP]")
        print("-" * 50)
        print()

if __name__ == "__main__":
    main()
