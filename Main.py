import requests

# ALERTAS FIXOS GENÉRICOS
alertas = {
    "chuva": " Alerta de chuva forte nas próximas horas.",
    "vento": " Alerta de ventos fortes em sua região.",
    "incendio": " Risco de incêndio devido ao tempo seco.",
    "seca": " Período de seca prolongada. Redobre os cuidados com água.",
    "frio": " Alerta de frio extremo. Temperaturas muito baixas previstas.",
    "tremores": " Tremores de terra detectados na sua região."
}

dicas = {
    "chuva": [
        "Evite áreas alagadas.",
        "Desligue aparelhos eletrônicos se houver risco de inundação.",
        "Fique em casa, se possível.",
        "Em caso de raios e trovões, desligue todos os eletrodomésticos da casa."
    ],
    "vento": [
        "Feche bem portas e janelas.",
        "Evite estacionar perto de árvores ou postes.",
        "Fique longe de fios caídos.",
        "Evite abrir janelas e portas sem necessidade."
    ],
    "incendio": [
        "Não faça queimadas.",
        "Mantenha baldes e mangueiras por perto.",
        "Avise os bombeiros ao notar fumaça em áreas verdes.",
        "Em caso de um incêndio em grande escala, evite tentar apagá-lo. Chame os bombeiros (183)."
    ],
    "seca": [
        "Evite desperdício de água.",
        "Beba bastante líquido.",
        "Cuidado com uso de fogo em áreas abertas.",
        "Evite usar fósforos perto de algum lugar com matas."
    ],
    "frio": [
        "Use agasalhos e mantenha-se aquecido.",
        "Evite sair de casa sem necessidade.",
        "Proteja animais de estimação e pessoas vulneráveis.",
        "Lembre-se de sempre ingerir coisas quentes para manter a temperatura do corpo estável."
    ],
    "tremores": [
        "Afaste-se de janelas e objetos que possam cair.",
        "Fique debaixo de uma mesa resistente.",
        "Saia do prédio com calma após os tremores.",
        "Não fique perto de lugares com vidros para que, em uma possível quebra, não te machuquem."
    ]
}


historico_alertas = []

# CHAVE API do OpenWeather
API_KEY = "bba256ce2faa3412fd0b4df4af8b0b13"

def consultar_clima(cidade):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={cidade}&appid={API_KEY}&units=metric&lang=pt_br"
    try:
        resposta = requests.get(url)
        dados = resposta.json()

        if resposta.status_code == 200:
            clima = dados['weather'][0]['description'].capitalize()
            temp = dados['main']['temp']
            umidade = dados['main']['humidity']
            vento = dados['wind']['speed']

            print(f"\nClima atual em {cidade.capitalize()}:")
            print(f"Condição: {clima}")
            print(f"Temperatura: {temp}°C")
            print(f"Umidade: {umidade}%")
            print(f"Vento: {vento} m/s\n")
        else:
            print("Cidade não encontrada. Verifique o nome e tente novamente.\n")
    except Exception as e:
        print("Erro ao acessar a API:", e)

def exibir_alerta(tipo):
    print("\n" + alertas[tipo])
    print("\nDicas de segurança:")
    for dica in dicas[tipo]:
        print(f"- {dica}")
    return dicas[tipo]

#menu
def escolher_opcao():
    while True:
        print("\n=== Sistema de Apoio a Desastres Naturais ===")
        print("1 - Chuva forte")
        print("2 - Ventos fortes")
        print("3 - Incêndio florestal")
        print("4 - Seca")
        print("5 - Frio extremo")
        print("6 - Tremores de terra")
        print("7 - Consultar clima em tempo real ")
        print("0 - Sair")
        escolha = input("Digite sua opção: ")

        if escolha in [str(i) for i in range(8)]:
            return escolha
        else:
            print("Entrada inválida. Tente novamente.")

def executar_programa():
    tipos = {
        "1": "chuva",
        "2": "vento",
        "3": "incendio",
        "4": "seca",
        "5": "frio",
        "6": "tremores"
    }

    while True:
        opcao = escolher_opcao()

        if opcao == "0":
            print("\nResumo de alertas consultados:")
            if not historico_alertas:
                print("Nenhum alerta consultado.")
            else:
                for i, item in enumerate(historico_alertas):
                    print(f"{i+1}. {item.capitalize()}")
            print("\nEncerrando o programa. Fique seguro!")
            break
        elif opcao == "7":
            cidade = input("Digite o nome da cidade: ")
            consultar_clima(cidade)
        else:
            tipo = tipos[opcao]
            exibir_alerta(tipo)
            historico_alertas.append(tipo)

executar_programa()
