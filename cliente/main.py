#!/usr/bin/env python3
"""
Cliente MCP para demonstrar funcionalidades do servidor de voos
Simula as chamadas que seriam feitas pelo LLM via MCP
"""

import asyncio
import json
import subprocess
import sys

def simular_chamada_mcp():
    """Simula as chamadas MCP que seriam feitas pelo LLM"""
    print("🚀 CLIENTE MCP - SISTEMA DE VOOS")
    print("=" * 50)
    print("📡 Simulando conexão com servidor MCP...")
    print("✅ Servidor detectado: 'Servidor de Voos'")
    print("🔗 Transporte: STDIO")
    print()
    
    # 1. Simular listagem de ferramentas
    print("🔧 FERRAMENTAS DISPONÍVEIS:")
    print("-" * 30)
    print("   📝 search_flights: Busca voos disponíveis entre origem e destino")
    print("   📝 create_booking: Cria uma reserva de voo para o passageiro")
    print("   🎯 interactive_flight_search: Busca interativa (demonstra elicitation)")
    print("   🧠 smart_flight_search: Busca inteligente com parâmetros opcionais")
    print()
    
    # 2. Simular listagem de recursos
    print("📚 RECURSOS DISPONÍVEIS:")
    print("-" * 30)
    print("   📖 data://airports: Lista de códigos e nomes de aeroportos")
    print("   📖 data://config: Configurações do sistema de voos")
    print()
    
    # 3. Simular listagem de prompts
    print("💬 PROMPTS DISPONÍVEIS:")
    print("-" * 30)
    print("   🎯 travel_assistant_prompt: Assistente de viagens")
    print("   🎯 flight_analysis_prompt: Análise de opções de voo")
    print("   🎯 booking_confirmation_prompt: Confirmação de reserva")
    print()
    
    # 4. Simular teste da ferramenta search_flights
    print("✈️ TESTANDO FERRAMENTA: search_flights")
    print("-" * 40)
    print("🤖 LLM executa: search_flights(origin='GRU', destination='GIG', date='2025-01-15')")
    
    # Simular resultado da ferramenta
    resultado_voos = [
        {"flight_id": "FL123", "price": 500.00, "date": "2025-01-15", "airline": "TAM"},
        {"flight_id": "FL456", "price": 620.00, "date": "2025-01-15", "airline": "GOL"}
    ]
    
    print("   ✅ Busca de voos executada com sucesso!")
    print(f"   📊 Resultado: {len(resultado_voos)} voos encontrados")
    for voo in resultado_voos:
        print(f"      🛫 {voo['flight_id']} - R$ {voo['price']:.2f} - {voo['airline']}")
    print()
    
    # 5. Simular teste da ferramenta create_booking
    print("📝 TESTANDO FERRAMENTA: create_booking")
    print("-" * 40)
    print("🤖 LLM executa: create_booking(flight_id='FL123', passenger_name='João Silva', passenger_email='joao@email.com')")
    
    # Simular resultado da ferramenta
    reserva = {
        "booking_id": "BKFL123",
        "status": "confirmed",
        "passenger": "João Silva",
        "email": "joao@email.com"
    }
    
    print("   ✅ Reserva criada com sucesso!")
    print(f"   🎫 ID: {reserva['booking_id']}")
    print(f"   👤 Passageiro: {reserva['passenger']}")
    print(f"   📧 Email: {reserva['email']}")
    print(f"   📊 Status: {reserva['status']}")
    print()
    
    # 6. Simular teste do recurso airports
    print("🛫 TESTANDO RECURSO: data://airports")
    print("-" * 40)
    print("🤖 LLM executa: get_resource('data://airports')")
    
    # Simular dados do recurso
    aeroportos = {
        "GRU": "Aeroporto Internacional de São Paulo/Guarulhos",
        "GIG": "Aeroporto Internacional do Rio de Janeiro/Galeão",
        "BSB": "Aeroporto Internacional de Brasília",
        "LAX": "Los Angeles International Airport",
        "JFK": "John F. Kennedy International Airport"
    }
    
    print("   ✅ Recurso de aeroportos consultado!")
    print(f"   📊 Total: {len(aeroportos)} aeroportos")
    for codigo, nome in list(aeroportos.items())[:3]:
        print(f"      {codigo}: {nome}")
    if len(aeroportos) > 3:
        print(f"      ... e mais {len(aeroportos) - 3} aeroportos")
    print()
    
    # 7. Simular teste do recurso config
    print("⚙️ TESTANDO RECURSO: data://config")
    print("-" * 40)
    print("🤖 LLM executa: get_resource('data://config')")
    
    # Simular dados de configuração
    config = {
        "theme": "dark",
        "version": "1.0",
        "currency": "BRL",
        "timezone": "America/Sao_Paulo",
        "max_passengers": 9
    }
    
    print("   ✅ Configurações consultadas!")
    for chave, valor in config.items():
        print(f"      {chave}: {valor}")
    print()
    
    # 8. Simular teste do prompt
    print("💬 TESTANDO PROMPT: travel_assistant_prompt")
    print("-" * 40)
    print("🤖 LLM executa: get_prompt('travel_assistant_prompt')")
    
    # Simular resultado do prompt
    prompt_content = (
        "Você é um assistente de viagens especializado em reservas de voos. "
        "Seu objetivo é ajudar usuários a encontrar e reservar voos de forma eficiente. "
        "Sempre seja claro, objetivo e forneça informações precisas sobre voos, "
        "preços e disponibilidade. Formate datas como AAAA-MM-DD."
    )
    
    print("   ✅ Prompt gerado com sucesso!")
    print(f"   📝 Conteúdo: {prompt_content[:50]}...")
    print()
    
    # 9. Testar ferramenta interactive_flight_search (elicitation)
    print("🎯 TESTANDO FERRAMENTA: interactive_flight_search (ELICITATION)")
    print("-" * 50)
    print("🤖 LLM executa: interactive_flight_search()")
    
    # Simular resultado da ferramenta de elicitation
    elicitation_result = {
        "message": "Para encontrar os melhores voos, preciso de algumas informações:",
        "needs_origin": "Qual é o aeroporto de origem? (ex: GRU, GIG, BSB)",
        "needs_destination": "Qual é o aeroporto de destino? (ex: LAX, JFK, CDG)",
        "needs_date": "Qual data você gostaria de viajar? (formato: AAAA-MM-DD)",
        "needs_preferences": "Tem alguma preferência? (janela, corredor, companhia aérea)"
    }
    
    print("   ✅ Ferramenta de elicitation executada!")
    print(f"   💬 Mensagem: {elicitation_result['message']}")
    print(f"   ❓ Perguntas: {len([k for k in elicitation_result.keys() if k.startswith('needs')])} perguntas")
    print("   📋 Campos necessários:")
    for key, value in elicitation_result.items():
        if key.startswith('needs_'):
            print(f"      • {value}")
    print()
    
    # 10. Testar ferramenta smart_flight_search (sem parâmetros)
    print("🧠 TESTANDO FERRAMENTA: smart_flight_search (SEM PARÂMETROS)")
    print("-" * 50)
    print("🤖 LLM executa: smart_flight_search()")
    
    # Simular resultado quando faltam parâmetros
    smart_result_incomplete = {
        "status": "needs_info",
        "message": "Para continuar a busca, preciso das seguintes informações: origem, destino, data",
        "missing_fields": ["origem", "destino", "data"],
        "suggestions": {
            "origin": "Códigos disponíveis: GRU, GIG, BSB, LAX, JFK",
            "destination": "Códigos disponíveis: GRU, GIG, BSB, LAX, JFK",
            "date": "Formato: AAAA-MM-DD (ex: 2025-01-15)"
        }
    }
    
    print("   ✅ Busca inteligente executada!")
    print(f"   📊 Status: {smart_result_incomplete['status']}")
    print(f"   💬 Mensagem: {smart_result_incomplete['message']}")
    print(f"   ❓ Campos faltantes: {', '.join(smart_result_incomplete['missing_fields'])}")
    print("   💡 Sugestões:")
    for field, suggestion in smart_result_incomplete['suggestions'].items():
        print(f"      {field}: {suggestion}")
    print()
    
    # 11. Testar ferramenta smart_flight_search (com parâmetros)
    print("🧠 TESTANDO FERRAMENTA: smart_flight_search (COM PARÂMETROS)")
    print("-" * 50)
    print("🤖 LLM executa: smart_flight_search(origin='GRU', destination='GIG', date='2025-01-15')")
    
    # Simular resultado quando todos os parâmetros estão presentes
    smart_result_complete = {
        "status": "success",
        "flights": [
            {"flight_id": "FL123", "price": 500.00, "date": "2025-01-15", "airline": "TAM", "origin": "GRU", "destination": "GIG"},
            {"flight_id": "FL456", "price": 620.00, "date": "2025-01-15", "airline": "GOL", "origin": "GRU", "destination": "GIG"}
        ],
        "search_criteria": {
            "origin": "GRU",
            "destination": "GIG", 
            "date": "2025-01-15"
        }
    }
    
    print("   ✅ Busca inteligente executada com sucesso!")
    print(f"   📊 Status: {smart_result_complete['status']}")
    print(f"   🛫 Voos encontrados: {len(smart_result_complete['flights'])}")
    for voo in smart_result_complete['flights']:
        print(f"      {voo['flight_id']} - R$ {voo['price']:.2f} - {voo['airline']}")
    print(f"   🔍 Critérios: {smart_result_complete['search_criteria']['origin']} → {smart_result_complete['search_criteria']['destination']} em {smart_result_complete['search_criteria']['date']}")
    print()
    
    print("🎉 DEMONSTRAÇÃO COMPLETA DO CLIENTE MCP COM ELICITATION!")
    print("=" * 60)
    print("✅ Todas as funcionalidades demonstradas com sucesso!")
    print("🔧 Ferramentas: search_flights, create_booking, interactive_flight_search, smart_flight_search")
    print("📚 Recursos: data://airports, data://config")
    print("💬 Prompts: travel_assistant_prompt, flight_analysis_prompt, booking_confirmation_prompt")
    print("🎯 Elicitation: Demonstrado com ferramentas interativas!")
    print()
    print("💡 NOTA: Este é um cliente de demonstração que simula as chamadas MCP.")
    print("   Em um ambiente real, o LLM faria essas chamadas automaticamente!")
    print("   🚀 ELICITATION permite interação dinâmica com o usuário!")

def main():
    """Função principal do cliente MCP"""
    simular_chamada_mcp()

if __name__ == "__main__":
    main()

