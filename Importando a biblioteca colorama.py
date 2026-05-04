# Tentativa de importar colorama
try:
    from colorama import Fore, Style, init
    init(autoreset=True)
    cores_ativas = True
except ModuleNotFoundError:
    # Caso não tenha colorama instalado
    cores_ativas = False

# Lista com os níveis do reservatório
niveis = [
    "Nível 1 - Muito baixo (crítico)",
    "Nível 2 - Baixo",
    "Nível 3 - Médio",
    "Nível 4 - Alto",
    "Nível 5 - Muito alto (alerta)"
]

# Função para definir cor
def definir_cor(nivel):
    if not cores_ativas:
        return ""  # Sem cor

    if nivel == 1:
        return Fore.RED
    elif nivel == 2:
        return Fore.YELLOW
    elif nivel == 3:
        return Fore.GREEN
    elif nivel == 4:
        return Fore.CYAN
    elif nivel == 5:
        return Fore.BLUE
    else:
        return Fore.WHITE

# Função principal
def monitorar_reservatorio():
    print("=== Monitoramento do Reservatório ===\n")

    for i in range(1, 6):
        cor = definir_cor(i)
        mensagem = niveis[i - 1]
        print(cor + mensagem)

    # Garante reset de estilo se tiver colorama
    if cores_ativas:
        print(Style.RESET_ALL)

# Executa o programa
monitorar_reservatorio()