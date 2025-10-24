#!/usr/bin/env python3
"""
Servidor web para frontend MCP Voo
Conecta o frontend HTML com o servidor MCP real via OpenAI
"""

import os
import sys
import json
import asyncio
import openai
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import requests
import threading
import time

# Configurações
MCP_SERVER_URL = "http://localhost:8080/mcp/"
OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')

if not OPENAI_API_KEY:
    print("❌ ERRO: Variável de ambiente OPENAI_API_KEY não definida!")
    print("Por favor, defina: export OPENAI_API_KEY='sua-chave-aqui'")
    sys.exit(1)

class MCPWebHandler(BaseHTTPRequestHandler):
    """Handler para requisições web do frontend"""
    
    def do_GET(self):
        """Serve arquivos estáticos"""
        if self.path == '/' or self.path == '/index.html':
            self.serve_file('index.html')
        elif self.path == '/favicon.ico':
            self.send_response(404)
            self.end_headers()
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_POST(self):
        """Processa mensagens do frontend"""
        if self.path == '/api/chat':
            self.handle_chat()
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_OPTIONS(self):
        """Handle CORS preflight requests"""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
    
    def serve_file(self, filename):
        """Serve arquivo HTML"""
        try:
            with open(filename, 'rb') as f:
                content = f.read()
            
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(content)
        except FileNotFoundError:
            self.send_response(404)
            self.end_headers()
    
    def handle_chat(self):
        """Processa mensagem do chat"""
        try:
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode('utf-8'))
            
            user_message = data.get('message', '')
            response = self.process_with_openai(user_message)
            
            # Enviar resposta
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            response_data = {
                'response': response,
                'timestamp': time.time(),
                'debug_info': {
                    'mcp_calls': getattr(self, '_mcp_calls', []),
                    'openai_calls': getattr(self, '_openai_calls', []),
                    'processing_time': time.time() - getattr(self, '_start_time', time.time())
                }
            }
            
            self.wfile.write(json.dumps(response_data).encode('utf-8'))
            
        except Exception as e:
            self.send_response(500)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            
            error_response = {
                'error': f'Erro interno: {str(e)}',
                'timestamp': time.time()
            }
            
            self.wfile.write(json.dumps(error_response).encode('utf-8'))
    
    def process_with_openai(self, user_message):
        """Processa mensagem usando OpenAI + MCP real"""
        try:
            # Inicializar debug tracking
            self._start_time = time.time()
            self._mcp_calls = []
            self._openai_calls = []
            
            # Configurar OpenAI
            client = openai.OpenAI(api_key=OPENAI_API_KEY)
            
            # Definir ferramentas MCP disponíveis
            mcp_tools = [
                {
                    "type": "function",
                    "function": {
                        "name": "search_flights",
                        "description": "Busca voos disponíveis entre origem e destino na data informada.",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "origin": {"type": "string", "description": "Aeroporto de origem (código IATA)"},
                                "destination": {"type": "string", "description": "Aeroporto de destino (código IATA)"},
                                "date": {"type": "string", "description": "Data da viagem (AAAA-MM-DD)"},
                            },
                            "required": ["origin", "destination", "date"],
                        },
                    },
                },
                {
                    "type": "function",
                    "function": {
                        "name": "create_booking",
                        "description": "Cria uma reserva de voo para o passageiro especificado.",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "flight_id": {"type": "string", "description": "ID do voo"},
                                "passenger_name": {"type": "string", "description": "Nome completo do passageiro"},
                                "passenger_email": {"type": "string", "description": "Email do passageiro"},
                            },
                            "required": ["flight_id", "passenger_name", "passenger_email"],
                        },
                    },
                },
                {
                    "type": "function",
                    "function": {
                        "name": "intelligent_flight_analysis",
                        "description": "Realiza uma análise inteligente de voos com base em critérios.",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "origin": {"type": "string", "description": "Aeroporto de origem (código IATA)"},
                                "destination": {"type": "string", "description": "Aeroporto de destino (código IATA)"},
                                "date": {"type": "string", "description": "Data da viagem (AAAA-MM-DD)"},
                                "budget": {"type": "number", "description": "Orçamento máximo para a viagem"},
                                "preferences": {"type": "object", "description": "Preferências adicionais", "default": {}},
                            },
                            "required": ["budget"],
                        },
                    },
                },
            ]
            
            # Primeira chamada para OpenAI decidir a ferramenta
            messages = [{"role": "user", "content": user_message}]
            
            # Debug: Registrar chamada OpenAI
            self._openai_calls.append({
                "step": "openai_analysis",
                "model": "gpt-3.5-turbo",
                "tools_available": len(mcp_tools),
                "timestamp": time.time()
            })
            
            openai_response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages,
                tools=mcp_tools,
                tool_choice="auto",
            )
            
            message = openai_response.choices[0].message
            
            if message.tool_calls:
                # OpenAI escolheu uma ferramenta
                tool_call = message.tool_calls[0]
                function_name = tool_call.function.name
                function_args = json.loads(tool_call.function.arguments)
                
                print(f"🔧 OpenAI escolheu: {function_name} com args: {function_args}")
                
                # Debug: Registrar chamada MCP
                self._mcp_calls.append({
                    "step": "mcp_call",
                    "function": function_name,
                    "args": function_args,
                    "timestamp": time.time()
                })
                
                # Chamar servidor MCP real
                mcp_result = self.call_mcp_server(function_name, function_args)
                
                if "error" in mcp_result:
                    return f"❌ Erro ao executar ferramenta MCP: {mcp_result['error']}"
                
                # Adicionar resultado da ferramenta ao histórico
                messages.append(message)
                messages.append({
                    "tool_call_id": tool_call.id,
                    "role": "tool",
                    "name": function_name,
                    "content": json.dumps(mcp_result),
                })
                
                # Debug: Registrar segunda chamada OpenAI
                self._openai_calls.append({
                    "step": "openai_final_response",
                    "model": "gpt-3.5-turbo",
                    "timestamp": time.time()
                })
                
                # Segunda chamada para OpenAI gerar resposta final
                final_response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=messages,
                )
                
                return final_response.choices[0].message.content
            else:
                # OpenAI responde diretamente
                return message.content
                
        except Exception as e:
            return f"❌ Erro ao processar: {str(e)}"
    
    def call_mcp_server(self, method, params=None):
        """Chama o servidor MCP real via HTTP"""
        try:
            headers = {'Content-Type': 'application/json'}
            payload = {
                "jsonrpc": "2.0",
                "method": method,
                "params": params if params is not None else {},
                "id": 1
            }
            
            print(f"📡 Chamando MCP: {method} com {params}")
            response = requests.post(MCP_SERVER_URL, headers=headers, data=json.dumps(payload), timeout=10)
            response.raise_for_status()
            
            result = response.json()
            print(f"✅ Resposta MCP: {result}")
            return result
            
        except requests.exceptions.ConnectionError:
            print("❌ Erro: Servidor MCP não está rodando em localhost:8080")
            return {"error": "Servidor MCP não disponível. Verifique se está rodando em localhost:8080"}
        except requests.exceptions.Timeout:
            print("❌ Erro: Timeout ao conectar com servidor MCP")
            return {"error": "Timeout ao conectar com servidor MCP"}
        except Exception as e:
            print(f"❌ Erro ao chamar MCP: {e}")
            return {"error": f"Erro ao chamar servidor MCP: {str(e)}"}

def run_server(port=3000):
    """Inicia servidor web"""
    server_address = ('', port)
    httpd = HTTPServer(server_address, MCPWebHandler)
    
    print(f"🌐 Servidor web rodando em http://localhost:{port}")
    print(f"📱 Acesse: http://localhost:{port}")
    print("🛑 Pressione Ctrl+C para parar")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 Servidor parado")
        httpd.shutdown()

if __name__ == "__main__":
    import sys
    
    port = 3000
    if len(sys.argv) > 1:
        port = int(sys.argv[1])
    
    # Mudar para diretório do frontend
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    run_server(port)
