# 🛫 MCP Voo - Sistema de Reservas Inteligente

> **Projeto de Estudo**: Implementação completa de um sistema MCP (Model Context Protocol) para reservas de voos com integração OpenAI e frontend web interativo.

## 📋 Sobre o Projeto

Este projeto foi desenvolvido como **estudo prático** do Model Context Protocol (MCP), demonstrando como criar um servidor MCP completo com:

- 🤖 **Integração OpenAI**: LLM escolhendo ferramentas automaticamente
- 🌐 **Frontend Web**: Interface visual com painel de debug em tempo real
- 📡 **Comunicação JSON-RPC 2.0**: Protocolo MCP padrão
- 🔧 **Debug Visual**: Rastreamento de chamadas em tempo real
- ✈️ **Sistema de Voos**: Simulação completa de reservas

## 🏗️ Arquitetura do Sistema

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │  Python Server  │    │  MCP Server     │
│   (HTML/JS)     │───▶│   (Port 3000)   │───▶│  (Port 8080)    │
│                 │    │                 │    │                 │
│ • Interface     │    │ • OpenAI API    │    │ • FastMCP 2.0   │
│ • Debug Panel   │    │ • JSON-RPC 2.0  │    │ • Ferramentas   │
│ • Chat UI       │    │ • HTTP Proxy    │    │ • Recursos      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 📁 Estrutura do Projeto

```
mcp-voo/
├── 📂 servidor/                 # Servidor MCP (FastMCP 2.0)
│   ├── server.py               # Servidor principal com ferramentas
│   └── __init__.py
├── 📂 frontend/                # Interface web interativa
│   ├── index.html              # Frontend com painel de debug
│   ├── server.py               # Servidor Python (proxy OpenAI)
│   └── test_frontend.py        # Testes do frontend
├── 📂 cliente/                 # Clientes de demonstração
│   ├── main.py                 # Cliente MCP simulado
│   ├── openai_client.py        # Cliente OpenAI real
│   ├── openai_demo.py          # Demo OpenAI + MCP
│   └── openai_integration.py   # Integração avançada
├── 📂 docs/                    # Documentação e imagens
│   └── frontend_debug_panel.png # Screenshot do painel de debug
├── 📄 requirements.txt         # Dependências Python
├── 📄 MCP.json                 # Configuração Cursor IDE
├── 📄 .cursorrules             # Regras do Cursor
└── 📄 README.md                # Este arquivo
```

## 🚀 Funcionalidades Implementadas

### 🔧 **Ferramentas MCP (Tools)**
- `search_flights()` - Busca voos entre aeroportos
- `create_booking()` - Cria reservas de voo
- `intelligent_flight_analysis()` - Análise inteligente com LLM externa
- `interactive_flight_search()` - Busca interativa (elicitation)
- `smart_flight_search()` - Busca inteligente com parâmetros opcionais

### 📚 **Recursos MCP (Resources)**
- `data://airports` - Lista de aeroportos disponíveis
- `data://config` - Configurações do sistema

### 💬 **Prompts MCP**
- `travel_assistant_prompt` - Assistente de viagens
- `flight_analysis_prompt` - Análise de opções de voo
- `booking_confirmation_prompt` - Confirmação de reserva

### 🎯 **Recursos Avançados**
- **Elicitation**: Solicitação dinâmica de informações
- **Server Logging**: Logs estruturados de operações
- **Progress Monitoring**: Relatórios de progresso em tempo real
- **LLM Sampling**: Integração com LLM externa
- **Message Handling**: Processamento de mensagens MCP
- **Client Roots**: Contexto local para servidores

## 🛠️ Instalação e Configuração

### 1. **Pré-requisitos**
```bash
# Python 3.8+
python --version

# OpenAI API Key
export OPENAI_API_KEY="sk-proj-..."
```

### 2. **Instalação**
```bash
# Clone o repositório
git clone <repo-url>
cd mcp-voo

# Crie ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows

# Instale dependências
pip install -r requirements.txt
```

### 3. **Configuração da API Key**
```bash
# Configure sua chave OpenAI
export OPENAI_API_KEY="sua-chave-openai-aqui"

# Para persistir entre sessões (Linux/Mac)
echo 'export OPENAI_API_KEY="sua-chave-aqui"' >> ~/.zshrc
```

## 🚀 Como Executar

### **Opção 1: Sistema Completo (Recomendado)**

```bash
# Terminal 1: Servidor MCP
source venv/bin/activate
python servidor/server.py

# Terminal 2: Frontend Web
cd frontend
source ../venv/bin/activate
python server.py

# Acesse: http://localhost:3000
```

### **Opção 2: Cliente de Demonstração**

```bash
# Cliente simulado (sem OpenAI)
python cliente/main.py

# Cliente OpenAI real
python cliente/openai_demo.py
```

## 🎯 Como Usar

### **1. Interface Web (Recomendado)**
1. Acesse http://localhost:3000
2. Clique em "🔧 Debug MCP" para ver comunicação em tempo real
3. Digite mensagens como:
   - "Buscar voos de São Paulo para Rio de Janeiro"
   - "Criar reserva no voo FL123 para João Silva"
   - "Fazer análise inteligente de voos"

### **2. Painel de Debug Visual**
- **Rastreamento em tempo real** das chamadas JSON-RPC 2.0
- **Status das conexões** (Frontend → Python → OpenAI → MCP)
- **Dados de debug** do servidor MCP
- **Timestamps** de cada operação

![Painel de Debug do Frontend](docs/frontend_debug_panel.png)

*Interface do frontend mostrando o painel de debug em tempo real com o fluxo de comunicação JSON-RPC 2.0*

### **3. Exemplos de Uso**

```bash
# Buscar voos
curl -X POST http://localhost:3000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Buscar voos de GRU para GIG em 2025-01-15"}'

# Criar reserva
curl -X POST http://localhost:3000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Reservar voo FL123 para João Silva com email joao@email.com"}'
```

## 🔍 Debug e Monitoramento

### **Painel de Debug Visual**
- Mostra cada etapa da comunicação
- Rastreia chamadas JSON-RPC 2.0
- Exibe dados de debug do servidor
- Status visual das conexões

### **Logs do Servidor**
```bash
# Logs estruturados com timestamps
2025-01-15 10:30:15 - Servidor de Voos - INFO - Operação: search_flights
2025-01-15 10:30:16 - Servidor de Voos - INFO - Operação: create_booking
```

### **Testes Automatizados**
```bash
# Teste do frontend
cd frontend
python test_frontend.py

# Teste do servidor MCP
curl http://localhost:8080/mcp/
```

## 📊 Fluxo de Dados

```
1. Usuário → Frontend (HTML/JS)
2. Frontend → Python Server (HTTP)
3. Python Server → OpenAI API
4. OpenAI → MCP Server (JSON-RPC 2.0)
5. MCP Server → Resposta
6. Resposta → Usuário (via Frontend)
```

## 🎓 Conceitos de Estudo

### **Model Context Protocol (MCP)**
- **Tools**: Ferramentas que o LLM pode chamar
- **Resources**: Dados que o LLM pode acessar
- **Prompts**: Templates de conversação
- **JSON-RPC 2.0**: Protocolo de comunicação

### **FastMCP Framework**
- **Decorators**: `@mcp.tool`, `@mcp.resource`, `@mcp.prompt`
- **Transport**: HTTP, STDIO, WebSocket
- **Elicitation**: Solicitação dinâmica de dados
- **Logging**: Logs estruturados

### **Integração OpenAI**
- **Function Calling**: LLM escolhendo ferramentas
- **Tool Choice**: Decisão automática de ferramentas
- **Message History**: Contexto de conversação

## 🐛 Troubleshooting

### **Problemas Comuns**

1. **"OPENAI_API_KEY não definida"**
   ```bash
   export OPENAI_API_KEY="sua-chave-aqui"
   ```

2. **"Servidor MCP não disponível"**
   ```bash
   # Verifique se está rodando
   curl http://localhost:8080/mcp/
   ```

3. **"Porta já em uso"**
   ```bash
   # Mate processos nas portas
   lsof -ti:3000 | xargs kill
   lsof -ti:8080 | xargs kill
   ```

## 📚 Recursos de Aprendizado

- [FastMCP Documentation](https://gofastmcp.com)
- [MCP Specification](https://modelcontextprotocol.io)
- [OpenAI Function Calling](https://platform.openai.com/docs/guides/function-calling)
- [JSON-RPC 2.0](https://www.jsonrpc.org/specification)

## 🤝 Contribuição

Este é um projeto de **estudo e demonstração**. Sinta-se livre para:
- Experimentar com novas ferramentas MCP
- Adicionar novos recursos
- Melhorar a interface
- Documentar descobertas

## 📄 Licença

Projeto educacional - livre para uso e modificação.

---

**🎯 Objetivo**: Demonstrar implementação completa de MCP com integração OpenAI e interface visual para aprendizado e experimentação.

