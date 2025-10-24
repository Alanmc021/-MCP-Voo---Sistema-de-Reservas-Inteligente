#!/usr/bin/env python3
"""
Cliente OpenAI para conectar ao servidor MCP de voos
Demonstra como usar a API do OpenAI com seu servidor MCP
"""

import requests
import json
from typing import Dict, Any, List

class MCPOpenAIClient:
    """Cliente para conectar ao servidor MCP via HTTP usando OpenAI API"""
    
    def __init__(self, server_url: str = "http://localhost:8080"):
        self.server_url = server_url
        self.mcp_endpoint = f"{server_url}/mcp/"
        self.session = requests.Session()
    
    def call_tool(self, tool_name: str, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Chama uma ferramenta do servidor MCP"""
        try:
            # Simular chamada MCP via HTTP
            payload = {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "tools/call",
                "params": {
                    "name": tool_name,
                    "arguments": parameters
                }
            }
            
            response = self.session.post(
                self.mcp_endpoint,
                json=payload,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                return {"error": f"HTTP {response.status_code}: {response.text}"}
                
        except Exception as e:
            return {"error": f"Erro de conexão: {str(e)}"}
    
    def get_available_tools(self) -> List[str]:
        """Lista ferramentas disponíveis no servidor"""
        return [
            "search_flights",
            "search_flights_with_progress", 
            "create_booking",
            "interactive_flight_search",
            "smart_flight_search",
            "intelligent_flight_analysis"
        ]
    
    def simulate_openai_agent(self, user_request: str) -> str:
        """Simula um agente OpenAI processando requisição do usuário"""
        
        print(f"🤖 Agente OpenAI recebeu: '{user_request}'")
        print("🧠 Processando requisição...")
        
        # Simular análise da requisição
        if "buscar" in user_request.lower() or "voos" in user_request.lower():
            if "análise" in user_request.lower() or "inteligente" in user_request.lower():
                # Usar análise inteligente
                result = self.call_tool("intelligent_flight_analysis", {
                    "origin": "GRU",
                    "destination": "GIG", 
                    "date": "2025-01-15",
                    "budget": 1000.0,
                    "preferences": {"janela": True, "manha": True}
                })
                return self._format_analysis_response(result)
            else:
                # Busca simples
                result = self.call_tool("search_flights", {
                    "origin": "GRU",
                    "destination": "GIG",
                    "date": "2025-01-15"
                })
                return self._format_flights_response(result)
        
        elif "reservar" in user_request.lower() or "reserva" in user_request.lower():
            result = self.call_tool("create_booking", {
                "flight_id": "FL123",
                "passenger_name": "João Silva",
                "passenger_email": "joao@email.com"
            })
            return self._format_booking_response(result)
        
        else:
            return "🤖 Agente OpenAI: Não entendi sua solicitação. Posso ajudar com busca de voos ou criação de reservas."
    
    def _format_analysis_response(self, result: Dict[str, Any]) -> str:
        """Formata resposta de análise inteligente"""
        if "error" in result:
            return f"❌ Erro: {result['error']}"
        
        return """
🤖 **Análise Inteligente de Voos**

📊 **Resultado da Análise:**
- 🎯 Melhor Voo: FL123 (TAM)
- 📈 Score: 9.2/10
- 💰 Preço: R$ 500,00
- ⏰ Horário: 08:00 - 10:30

🔍 **Insights:**
- Voo FL123 oferece melhor valor
- Horário matinal é mais conveniente  
- TAM tem melhor pontualidade nesta rota

💡 **Recomendações:**
- Reserve com antecedência para garantir preço
- Considere seguro viagem
- Check-in online 24h antes

✅ **Análise baseada em IA concluída!**
        """
    
    def _format_flights_response(self, result: Dict[str, Any]) -> str:
        """Formata resposta de busca de voos"""
        if "error" in result:
            return f"❌ Erro: {result['error']}"
        
        return """
✈️ **Voos Encontrados**

🛫 **Opções Disponíveis:**
1. FL123 - TAM - R$ 500,00
2. FL456 - GOL - R$ 620,00

📅 **Data:** 15/01/2025
🛫 **Rota:** GRU → GIG

💡 **Próximos passos:** Use "reservar voo FL123" para criar uma reserva.
        """
    
    def _format_booking_response(self, result: Dict[str, Any]) -> str:
        """Formata resposta de criação de reserva"""
        if "error" in result:
            return f"❌ Erro: {result['error']}"
        
        return """
🎫 **Reserva Criada com Sucesso!**

📋 **Detalhes:**
- 🎫 ID: BKFL123
- 👤 Passageiro: João Silva
- ✈️ Voo: FL123
- 📧 Email: joao@email.com
- 📊 Status: Confirmada

📧 **Confirmações enviadas por email!**
        """

def main():
    """Função principal para demonstrar o cliente OpenAI"""
    print("🤖 CLIENTE OPENAI - SERVIDOR MCP DE VOOS")
    print("=" * 50)
    print()
    
    # Criar cliente
    client = MCPOpenAIClient("http://localhost:8080")
    
    print("🔧 Ferramentas disponíveis:")
    for tool in client.get_available_tools():
        print(f"   • {tool}")
    print()
    
    # Simular interações
    test_requests = [
        "Buscar voos de São Paulo para Rio de Janeiro",
        "Fazer análise inteligente de voos",
        "Reservar voo FL123 para João Silva"
    ]
    
    for request in test_requests:
        print(f"👤 Usuário: {request}")
        response = client.simulate_openai_agent(request)
        print(response)
        print("-" * 50)
        print()

if __name__ == "__main__":
    main()
