from fastmcp import FastMCP
import logging
import time
from datetime import datetime

# Configurar logging para o servidor
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("Servidor de Voos")

# Inicializa uma instância do servidor MCP
mcp = FastMCP("Servidor de Voos")

def log_operation(operation: str, details: dict = None):
    """Função auxiliar para logging estruturado"""
    log_data = {
        "msg": f"Operação: {operation}",
        "extra": {
            "timestamp": datetime.now().isoformat(),
            "server": "Servidor de Voos",
            "operation": operation,
            **(details or {})
        }
    }
    logger.info(log_data["msg"], extra=log_data["extra"])

# === Ferramenta: buscar voos ===
@mcp.tool
def search_flights(origin: str, destination: str, date: str):
    """Busca voos disponíveis entre origem e destino na data informada."""
    start_time = time.time()
    
    # Log da operação
    log_operation("search_flights", {
        "origin": origin,
        "destination": destination,
        "date": date,
        "status": "iniciada"
    })
    
    try:
        # Simular busca de voos
        flights = [
            {"flight_id": "FL123", "price": 500.00, "date": date, "airline": "TAM"},
            {"flight_id": "FL456", "price": 620.00, "date": date, "airline": "GOL"}
        ]
        
        execution_time = time.time() - start_time
        
        # Log do resultado
        log_operation("search_flights", {
            "origin": origin,
            "destination": destination,
            "date": date,
            "status": "concluída",
            "flights_found": len(flights),
            "execution_time_ms": round(execution_time * 1000, 2)
        })
        
        return flights
        
    except Exception as e:
        # Log de erro
        log_operation("search_flights", {
            "origin": origin,
            "destination": destination,
            "date": date,
            "status": "erro",
            "error": str(e)
        })
        raise

# === Ferramenta: buscar voos com progresso ===
@mcp.tool
def search_flights_with_progress(origin: str, destination: str, date: str):
    """Busca voos com relatórios de progresso em tempo real."""
    start_time = time.time()
    
    # Log da operação
    log_operation("search_flights_with_progress", {
        "origin": origin,
        "destination": destination,
        "date": date,
        "status": "iniciada"
    })
    
    try:
        # Simular progresso da busca
        print("🔄 Progress: 0% - Iniciando busca de voos...")
        time.sleep(0.1)
        
        print("🔄 Progress: 25% - Consultando TAM...")
        time.sleep(0.1)
        
        print("🔄 Progress: 50% - Consultando GOL...")
        time.sleep(0.1)
        
        print("🔄 Progress: 75% - Consultando LATAM...")
        time.sleep(0.1)
        
        # Simular busca de voos
        flights = [
            {"flight_id": "FL123", "price": 500.00, "date": date, "airline": "TAM"},
            {"flight_id": "FL456", "price": 620.00, "date": date, "airline": "GOL"},
            {"flight_id": "FL789", "price": 580.00, "date": date, "airline": "LATAM"}
        ]
        
        print("🔄 Progress: 100% - Busca concluída!")
        
        execution_time = time.time() - start_time
        
        # Log do resultado
        log_operation("search_flights_with_progress", {
            "origin": origin,
            "destination": destination,
            "date": date,
            "status": "concluída",
            "flights_found": len(flights),
            "execution_time_ms": round(execution_time * 1000, 2)
        })
        
        return flights
        
    except Exception as e:
        # Log de erro
        log_operation("search_flights_with_progress", {
            "origin": origin,
            "destination": destination,
            "date": date,
            "status": "erro",
            "error": str(e)
        })
        raise

# === Ferramenta: criar reserva ===
@mcp.tool
def create_booking(flight_id: str, passenger_name: str, passenger_email: str):
    """Cria uma reserva de voo para o passageiro especificado."""
    start_time = time.time()
    
    # Log da operação
    log_operation("create_booking", {
        "flight_id": flight_id,
        "passenger_name": passenger_name,
        "passenger_email": passenger_email,
        "status": "iniciada"
    })
    
    try:
        # Criar reserva
        booking_id = f"BK{flight_id}"
        booking = {
            "booking_id": booking_id,
            "status": "confirmed",
            "passenger": passenger_name,
            "email": passenger_email
        }
        
        execution_time = time.time() - start_time
        
        # Log do resultado
        log_operation("create_booking", {
            "flight_id": flight_id,
            "passenger_name": passenger_name,
            "booking_id": booking_id,
            "status": "concluída",
            "execution_time_ms": round(execution_time * 1000, 2)
        })
        
        return booking
        
    except Exception as e:
        # Log de erro
        log_operation("create_booking", {
            "flight_id": flight_id,
            "passenger_name": passenger_name,
            "status": "erro",
            "error": str(e)
        })
        raise

# === Ferramenta: busca interativa de voos (com elicitation) ===
@mcp.tool
def interactive_flight_search():
    """Busca voos de forma interativa, solicitando informações do usuário conforme necessário."""
    start_time = time.time()
    
    # Log da operação
    log_operation("interactive_flight_search", {
        "status": "iniciada",
        "type": "elicitation"
    })
    
    try:
        # Esta ferramenta demonstra como o servidor pode solicitar informações
        # do usuário durante a execução usando elicitation
        
        # Simula uma busca que precisa de mais informações
        result = {
            "message": "Para encontrar os melhores voos, preciso de algumas informações:",
            "needs_origin": "Qual é o aeroporto de origem? (ex: GRU, GIG, BSB)",
            "needs_destination": "Qual é o aeroporto de destino? (ex: LAX, JFK, CDG)",
            "needs_date": "Qual data você gostaria de viajar? (formato: AAAA-MM-DD)",
            "needs_preferences": "Tem alguma preferência? (janela, corredor, companhia aérea)"
        }
        
        execution_time = time.time() - start_time
        
        # Log do resultado
        log_operation("interactive_flight_search", {
            "status": "concluída",
            "type": "elicitation",
            "questions_asked": 4,
            "execution_time_ms": round(execution_time * 1000, 2)
        })
        
        return result
        
    except Exception as e:
        # Log de erro
        log_operation("interactive_flight_search", {
            "status": "erro",
            "type": "elicitation",
            "error": str(e)
        })
        raise

# === Ferramenta: busca de voos com elicitation real ===
@mcp.tool
def smart_flight_search(origin: str = None, destination: str = None, date: str = None):
    """Busca voos inteligente que solicita informações faltantes do usuário."""
    start_time = time.time()
    
    # Log da operação
    log_operation("smart_flight_search", {
        "origin": origin,
        "destination": destination,
        "date": date,
        "status": "iniciada",
        "type": "smart_elicitation"
    })
    
    try:
        # Lista de informações que ainda precisam ser coletadas
        missing_info = []
        
        if not origin:
            missing_info.append("origem")
        if not destination:
            missing_info.append("destino") 
        if not date:
            missing_info.append("data")
        
        execution_time = time.time() - start_time
        
        # Se faltam informações, retorna uma solicitação estruturada
        if missing_info:
            result = {
                "status": "needs_info",
                "message": f"Para continuar a busca, preciso das seguintes informações: {', '.join(missing_info)}",
                "missing_fields": missing_info,
                "suggestions": {
                    "origin": "Códigos disponíveis: GRU, GIG, BSB, LAX, JFK",
                    "destination": "Códigos disponíveis: GRU, GIG, BSB, LAX, JFK", 
                    "date": "Formato: AAAA-MM-DD (ex: 2025-01-15)"
                }
            }
            
            # Log do resultado (informações faltantes)
            log_operation("smart_flight_search", {
                "origin": origin,
                "destination": destination,
                "date": date,
                "status": "needs_info",
                "missing_fields": missing_info,
                "execution_time_ms": round(execution_time * 1000, 2)
            })
            
            return result
        
        # Se todas as informações estão disponíveis, retorna os voos
        flights = [
            {"flight_id": "FL123", "price": 500.00, "date": date, "airline": "TAM", "origin": origin, "destination": destination},
            {"flight_id": "FL456", "price": 620.00, "date": date, "airline": "GOL", "origin": origin, "destination": destination}
        ]
        
        result = {
            "status": "success",
            "flights": flights,
            "search_criteria": {
                "origin": origin,
                "destination": destination,
                "date": date
            }
        }
        
        # Log do resultado (busca bem-sucedida)
        log_operation("smart_flight_search", {
            "origin": origin,
            "destination": destination,
            "date": date,
            "status": "success",
            "flights_found": len(flights),
            "execution_time_ms": round(execution_time * 1000, 2)
        })
        
        return result
        
    except Exception as e:
        # Log de erro
        log_operation("smart_flight_search", {
            "origin": origin,
            "destination": destination,
            "date": date,
            "status": "erro",
            "error": str(e)
        })
        raise

# === Recurso: lista de aeroportos ===
@mcp.resource("data://airports")
def get_airports():
    """Retorna uma lista de códigos e nomes de aeroportos."""
    start_time = time.time()
    
    # Log da operação
    log_operation("get_airports", {
        "status": "iniciada",
        "type": "resource"
    })
    
    try:
        airports = {
            "GRU": "Aeroporto Internacional de São Paulo/Guarulhos",
            "GIG": "Aeroporto Internacional do Rio de Janeiro/Galeão",
            "BSB": "Aeroporto Internacional de Brasília",
            "LAX": "Los Angeles International Airport",
            "JFK": "John F. Kennedy International Airport"
        }
        
        execution_time = time.time() - start_time
        
        # Log do resultado
        log_operation("get_airports", {
            "status": "concluída",
            "type": "resource",
            "airports_count": len(airports),
            "execution_time_ms": round(execution_time * 1000, 2)
        })
        
        return airports
        
    except Exception as e:
        # Log de erro
        log_operation("get_airports", {
            "status": "erro",
            "type": "resource",
            "error": str(e)
        })
        raise

# === Recurso: configurações do sistema ===
@mcp.resource("data://config")
def get_config():
    """Fornece as configurações do sistema de voos."""
    start_time = time.time()
    
    # Log da operação
    log_operation("get_config", {
        "status": "iniciada",
        "type": "resource"
    })
    
    try:
        config = {
            "theme": "dark",
            "version": "1.0",
            "currency": "BRL",
            "timezone": "America/Sao_Paulo",
            "max_passengers": 9
        }
        
        execution_time = time.time() - start_time
        
        # Log do resultado
        log_operation("get_config", {
            "status": "concluída",
            "type": "resource",
            "config_keys": list(config.keys()),
            "execution_time_ms": round(execution_time * 1000, 2)
        })
        
        return config
        
    except Exception as e:
        # Log de erro
        log_operation("get_config", {
            "status": "erro",
            "type": "resource",
            "error": str(e)
        })
        raise

# === Prompt: assistente de viagens ===
@mcp.prompt
def travel_assistant_prompt():
    """Prompt otimizado para assistente de viagens."""
    return (
        "Você é um assistente de viagens especializado em reservas de voos. "
        "Seu objetivo é ajudar usuários a encontrar e reservar voos de forma eficiente. "
        "Sempre seja claro, objetivo e forneça informações precisas sobre voos, "
        "preços e disponibilidade. Formate datas como AAAA-MM-DD."
    )

# === Prompt: análise de voos ===
@mcp.prompt
def flight_analysis_prompt(destination: str, budget: float, preferences: dict):
    """Gera prompt para análise de opções de voo."""
    return f"""
    Analise as opções de voo para {destination} considerando:
    - Orçamento máximo: R$ {budget:.2f}
    - Preferências: {preferences}
    
    Forneça uma análise detalhada das melhores opções disponíveis,
    considerando custo-benefício, horários e conveniência.
    """

# === Prompt: confirmação de reserva ===
@mcp.prompt
def booking_confirmation_prompt(passenger_name: str, flight_details: dict):
    """Gera prompt de confirmação de reserva."""
    return f"""
    Confirmação de Reserva para {passenger_name}:
    
    Voo: {flight_details.get('flight_id', 'N/A')}
    Origem: {flight_details.get('origin', 'N/A')}
    Destino: {flight_details.get('destination', 'N/A')}
    Data: {flight_details.get('date', 'N/A')}
    Preço: R$ {flight_details.get('price', 0):.2f}
    
    Por favor, confirme os detalhes da reserva e forneça instruções
    para os próximos passos.
    """

# === Ferramenta: análise inteligente com LLM externa ===
@mcp.tool
def intelligent_flight_analysis(origin: str, destination: str, date: str, budget: float, preferences: dict):
    """Análise inteligente de voos usando LLM externa antes de retornar para LLM final."""
    start_time = time.time()
    
    # Log da operação
    log_operation("intelligent_flight_analysis", {
        "origin": origin,
        "destination": destination,
        "date": date,
        "budget": budget,
        "preferences": preferences,
        "status": "iniciada"
    })
    
    try:
        # Simular chamada para LLM externa (análise)
        print("🤖 CHAMANDO LLM EXTERNA PARA ANÁLISE...")
        print("📡 Conectando com serviço de análise inteligente...")
        
        # Simular dados de voos
        flights_data = [
            {"flight_id": "FL123", "price": 500.00, "airline": "TAM", "departure": "08:00", "arrival": "10:30"},
            {"flight_id": "FL456", "price": 620.00, "airline": "GOL", "departure": "14:00", "arrival": "16:30"},
            {"flight_id": "FL789", "price": 580.00, "airline": "LATAM", "departure": "20:00", "arrival": "22:30"}
        ]
        
        # Simular análise da LLM externa
        print("🧠 LLM Externa analisando dados...")
        time.sleep(0.2)
        
        # Simular resposta da LLM externa
        llm_analysis = {
            "best_flight": "FL123",
            "reason": "Melhor custo-benefício considerando orçamento e preferências",
            "score": 9.2,
            "alternatives": ["FL789", "FL456"],
            "insights": [
                "Voo FL123 oferece melhor valor",
                "Horário matinal é mais conveniente",
                "TAM tem melhor pontualidade nesta rota"
            ],
            "recommendations": [
                "Reserve com antecedência para garantir preço",
                "Considere seguro viagem",
                "Check-in online 24h antes"
            ]
        }
        
        print("✅ Análise da LLM Externa concluída!")
        
        # Estruturar resposta para LLM final
        result = {
            "status": "success",
            "flights": flights_data,
            "llm_analysis": llm_analysis,
            "search_criteria": {
                "origin": origin,
                "destination": destination,
                "date": date,
                "budget": budget,
                "preferences": preferences
            },
            "processing_notes": {
                "llm_external_used": True,
                "analysis_timestamp": datetime.now().isoformat(),
                "confidence_score": llm_analysis["score"]
            }
        }
        
        execution_time = time.time() - start_time
        
        # Log do resultado
        log_operation("intelligent_flight_analysis", {
            "origin": origin,
            "destination": destination,
            "date": date,
            "status": "concluída",
            "llm_analysis_score": llm_analysis["score"],
            "best_flight": llm_analysis["best_flight"],
            "execution_time_ms": round(execution_time * 1000, 2)
        })
        
        return result
        
    except Exception as e:
        # Log de erro
        log_operation("intelligent_flight_analysis", {
            "origin": origin,
            "destination": destination,
            "date": date,
            "status": "erro",
            "error": str(e)
        })
        raise

# === Execução do servidor ===
if __name__ == "__main__":
    # Para desenvolvimento local (STDIO - Cursor)
    # mcp.run()
    
    # Para agente externo via HTTP (OpenAI API)
    mcp.run(transport="http", host="0.0.0.0", port=8080)
