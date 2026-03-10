"""
    ATENÇÃO – CÓDIGO EDUCACIONAL (NÃO UTILIZAR EM PRODUÇÃO)

    Este código foi desenvolvido exclusivamente para fins didáticos,
    no contexto da disciplina Tecnologias e Programação Integrada.

    O objetivo é demonstrar o uso de LLMs/SLMs com tool calling, permitindo
    que um modelo de linguagem decida qual função Python executar a
    partir de uma entrada em linguagem natural.

    IMPORTANTE:
    - Este código NÃO possui guardrails de segurança.
    - Não há validação robusta de entrada.
    - Não há controle de permissões ou autenticação.
    - Não há proteção contra uso indevido, chamadas indevidas ou escrita não autorizada.
    - NÃO deve ser executado em ambientes de produção.

    Antes de qualquer uso real, seria necessário implementar:
    - Validações de entrada
    - Controle de acesso
    - Limitação de escopo das tools
    - Logs, auditoria e monitoramento
    - Tratamento de erros e exceções
    - Políticas de segurança e compliance

    Autor: Prof. Victor

"""
import os
import json
#from openai import OpenAI
from tools import *
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
client = Groq()

tools = [
    {
        "type": "function",
        "function": {
            "name": "consultar_status_pedido",
            "description": "Consulta o status de um pedido",
            "parameters": {
                "type": "object",
                "properties": {
                    "pedido_id": {
                        "type": "integer",
                        "description": "ID do pedido"
                    }
                },
                "required": ["pedido_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "gerar_boleto",
            "description": "Gera um boleto para o cliente",
            "parameters": {
                "type": "object",
                "properties": {
                    "email": {
                        "type": "string",
                        "description": "Email do cliente"
                    }
                },
                "required": ["email"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "agendar_consulta",
            "description": "Agenda uma consulta",
            "parameters": {
                "type": "object",
                "properties": {
                    "data": {"type": "string"},
                    "hora": {"type": "string"}
                },
                "required": ["data", "hora"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "somar",
            "description": "Soma dois números",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "integer"},
                    "b": {"type": "integer"}
                },
                "required": ["a", "b"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "multiplicar",
            "description": "Multiplica dois números",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "integer"},
                    "b": {"type": "integer"}
                },
                "required": ["a", "b"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "subtrair",
            "description": "Subtrae dois números",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "integer"},
                    "b": {"type": "integer"}
                },
                "required": ["a", "b"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "dividir",
            "description": "Divide dois números",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "integer"},
                    "b": {"type": "integer"}
                },
                "required": ["a", "b"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "celsius_para_fahrenheit",
            "description": "Converte de Celsius para Fahrenheit",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "integer"}
                },
                "required": ["a"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "fahrenheit_para_celsius",
            "description": "Converte de Fahrenheit para Celsius",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "integer"}
                },
                "required": ["a"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "buscar_produto",
            "description": "Busca um produto do dicionário produtos",
            "parameters": {
                "type": "object",
                "properties": {
                    "nome_produto": {"type": "string"}
                },
                "required": ["nome_produto"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "verificar_estoque",
            "description": "Verifica o estoque do dicionário estoque",
            "parameters": {
                "type": "object",
                "properties": {
                    "nome_produto": {"type": "string"}
                },
                "required": ["nome_produto"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "criar_evento",
            "description": "Adiciona à lista eventos uma lista com titulo e data",
            "parameters": {
                "type": "object",
                "properties": {
                    "titulo": {"type": "string"},
                    "data": {"type": "string"}
                },
                "required": ["titulo", "data"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "listar_evento",
            "description": "Mostra o conteúdo da lista eventos",
            "parameters": {
                "type": "object",
                "properties": {
                    "titulo": {"type": "string"},
                    "data": {"type": "string"}
                },
                "required": ["titulo", "data"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "buscar_clima",
            "description": "Diz como está o clima em uma certa cidade",
            "parameters": {
                "type": "object",
                "properties": {
                    "cidade": {"type": "string"}
                },
                "required": ["cidade"]
            }
        }
    }
]

def perguntar(pergunta: str):
    response = client.chat.completions.create(
        # model="gpt-4o-mini",
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": "Você é um assistente que decide qual função usar."},
            {"role": "user", "content": pergunta}
        ],
        tools=tools,
        tool_choice="auto",
        temperature=0
    )

    message = response.choices[0].message

    if message.tool_calls:
        tool_call = message.tool_calls[0]
        tool_name = tool_call.function.name
        args = json.loads(tool_call.function.arguments)

        print(f"Tool chamada: {tool_name}")
        print(f"Argumentos: {args}")

        if tool_name == "consultar_status_pedido":
            return consultar_status_pedido(**args)

        if tool_name == "gerar_boleto":
            return gerar_boleto(**args)

        if tool_name == "agendar_consulta":
            return agendar_consulta(**args)
        
        if tool_name == "somar":
            return somar(**args)

        if tool_name == "multiplicar":
            return multiplicar(**args)
        
        if tool_name == "subtrair":
            return subtrair(**args)
        
        if tool_name == "multiplicar":
            return multiplicar(**args)
        
        if tool_name == "dividir":
            return dividir(**args)
        
        if tool_name == "celsius_para_fahrenheit":
            return celsius_para_fahrenheit(**args)
        
        if tool_name == "fahrenheit_para_celsius":
            return fahrenheit_para_celsius(**args)
        
        if tool_name == "buscar_produto":
            return buscar_produto(**args)
        
        if tool_name == "verificar_estoque":
            return verificar_estoque(**args)
        
        if tool_name == "criar_evento":
            return criar_evento(**args)
        
        if tool_name == "listar_eventos":
            return listar_eventos(**args)
        
        if tool_name == "buscar_clima":
            return buscar_clima(**args)        

    return message.content


print(perguntar("Qual o status do pedido 1029?"))
print(perguntar("Qual o clima em sao paulo?"))
print(perguntar("Qual a soma de 2 com 7"))