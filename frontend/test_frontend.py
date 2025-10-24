#!/usr/bin/env python3
"""
Teste do frontend MCP Voo
Demonstra como usar o frontend HTML com servidor MCP
"""

import requests
import json
import time

def test_frontend():
    """Testa o frontend MCP Voo"""
    print("🌐 TESTANDO FRONTEND MCP VOO")
    print("=" * 50)
    print()
    
    # URL do servidor
    base_url = "http://localhost:3000"
    
    # Testar se servidor está rodando
    try:
        response = requests.get(base_url, timeout=5)
        print("✅ Servidor web ativo")
    except requests.exceptions.ConnectionError:
        print("❌ Servidor web não está rodando")
        print("💡 Execute: cd frontend && python server.py")
        return
    except Exception as e:
        print(f"❌ Erro ao conectar: {e}")
        return
    
    # Testar API de chat
    test_messages = [
        "Buscar voos de São Paulo para Rio de Janeiro",
        "Fazer análise inteligente de voos",
        "Reservar voo FL123 para João Silva",
        "Mostrar aeroportos disponíveis"
    ]
    
    print("🤖 TESTANDO API DE CHAT:")
    print("-" * 30)
    
    for i, message in enumerate(test_messages, 1):
        print(f"\n📝 Teste {i}: {message}")
        
        try:
            # Enviar mensagem para API
            response = requests.post(
                f"{base_url}/api/chat",
                json={"message": message},
                headers={"Content-Type": "application/json"},
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Resposta: {data['response'][:100]}...")
            else:
                print(f"❌ Erro HTTP: {response.status_code}")
                
        except Exception as e:
            print(f"❌ Erro: {e}")
        
        time.sleep(1)
    
    print("\n🎉 TESTE CONCLUÍDO!")
    print("=" * 50)
    print("🌐 Acesse: http://localhost:3000")
    print("💡 Use o navegador para interagir com a interface!")

if __name__ == "__main__":
    test_frontend()
