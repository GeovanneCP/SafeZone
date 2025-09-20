🌍 Sistema de Apoio a Desastres Naturais

Este projeto é um sistema em Python que auxilia usuários em situações de desastres naturais, oferecendo alertas, dicas de segurança e a possibilidade de consultar o clima em tempo real utilizando a API do OpenWeather
.

🚀 Funcionalidades

Alertas para:

🌧️ Chuva forte

💨 Ventos fortes

🔥 Incêndios florestais

🌵 Seca

🥶 Frio extremo

🌎 Tremores de terra

Exibição de dicas de segurança específicas para cada tipo de desastre.

Consulta de condições climáticas em tempo real (temperatura, umidade, vento, descrição do clima) a partir da API OpenWeather.

Histórico dos alertas consultados durante a execução.

📦 Pré-requisitos

Python 3.x

Biblioteca requests instalada:

pip install requests


Uma chave válida da API OpenWeather (já existe uma no código, mas recomenda-se usar a sua própria).

▶️ Como executar

Clone este repositório ou baixe o arquivo Main.py.

Execute o programa no terminal:

python Main.py


Navegue pelo menu interativo para visualizar alertas ou consultar o clima em tempo real.

📋 Exemplo de Uso
=== Sistema de Apoio a Desastres Naturais ===
1 - Chuva forte
2 - Ventos fortes
3 - Incêndio florestal
4 - Seca
5 - Frio extremo
6 - Tremores de terra
7 - Consultar clima em tempo real
0 - Sair
Digite sua opção:


Ao selecionar um alerta, o sistema mostra mensagem de aviso + dicas de segurança.

Ao escolher a opção 7, é possível consultar o clima de uma cidade digitando seu nome.

🔑 Configuração da API

No arquivo Main.py, substitua a variável API_KEY pela sua chave pessoal da OpenWeather:

API_KEY = "sua_chave_aqui"

📌 Observações

O programa é totalmente interativo via terminal.

Pode ser expandido para envio de notificações automáticas ou integração com sistemas de emergência.
