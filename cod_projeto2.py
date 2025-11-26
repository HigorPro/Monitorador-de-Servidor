import os

class Servidor:
    def __init__(self, ip):
        # O construtor recebe o IP e guarda dentro do objeto
        self.ip = ip

    def verificar_status(self):
        # Monta o comando de ping do Windows (-n 1 significa tentar 1 vez)
        # > nul serve para não sujar a tela com o texto do ping
        comando = f"ping -n 1 {self.ip} > nul"
        
        # Executa o comando no sistema
        resposta = os.system(comando)
        
        # No Windows, se a resposta for 0, significa que funcionou (Online)
        if resposta == 0:
            print(f"O servidor {self.ip} está ONLINE ✅")
        else:
            print(f"O servidor {self.ip} está OFFLINE ❌")

# --- USO DO CÓDIGO ---

# 1. Cria o objeto com o IP que o Davi passou
servidor_do_projeto = Servidor("172.16.50.1")

# 2. Chama o método para testar
print("Testando conexão...")
servidor_do_projeto.verificar_status()
