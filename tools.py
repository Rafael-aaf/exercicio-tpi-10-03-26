def consultar_status_pedido(pedido_id: int):
    pedidos = {
        1029: "Em separação",
        2040: "Enviado",
        3001: "Entregue"
    }
    return pedidos.get(pedido_id, "Pedido não encontrado")

def gerar_boleto(email: str):
    return f"Boleto gerado e enviado para {email}"

def agendar_consulta(data: str, hora: str):
    return f"Consulta agendada para {data} às {hora}"

def somar(a, b):
    return a + b

def multiplicar(a, b):
    return a * b

def subtrair(a, b):
    return a - b

def dividir(a, b):
    return a / b

def celsius_para_fahrenheit(a):
    return (a * 1.8) + 32

def fahrenheit_para_celsius(a):
    return (a - 32) / 1.8

def buscar_produto(nome_produto):

    produtos = {
    "notebook": 4500,
    "mouse": 80,
    "teclado": 150
    }
    
    if nome_produto in produtos:
        return produtos[nome_produto]
    else:
        return f"Produto não encontrado"

def verificar_estoque(nome_produto):
    
    estoque = {
    "notebook": 5,
    "mouse": 20,
    "teclado": 8
    }

    return estoque[nome_produto]

eventos = []

def criar_evento(titulo, data):
    eventos.append([titulo, data])

def listar_eventos():
    return eventos

def buscar_clima(cidade):
    
    clima = {
    "sao paulo": "24°C e nublado",
    "bauru": "30°C e ensolarado",
    "curitiba": "18°C e chuvoso"
    }

    return clima[cidade]