# 🤖 Projeto Jarvis - Assistente Virtual

Este é o **Jarvis**, um projeto de assistente virtual em Python capaz de ouvir comandos de voz, processar informações, responder por áudio e se comunicar com dispositivos externos via comunicação Serial (como Arduino).

---

## 🚀 Funcionalidades

*   🎤 **Reconhecimento de Voz:** Ouve comandos através do microfone em tempo real.
*   🗣️ **Síntese de Voz (TTS):** Responde os comandos por voz de forma humanizada.
*   🔌 **Conexão Serial:** Envia e recebe dados para controle de hardware externo.
*   Esse projeto tambem possuir forma web.(ela fuciona como um controle remoto do computador)

---

## 🛠️ Tecnologias e Bibliotecas Utilizadas

O projeto foi desenvolvido em **Python 3.12** utilizando as seguintes bibliotecas:

*   [SpeechRecognition](https://pypi.org/project/SpeechRecognition/) - Para captura e tradução de voz para texto.
*   [PyAudio](https://pypi.org/project/PyAudio/) - Driver essencial para comunicação com o microfone no Windows.
*   [pyttsx3](https://pypi.org/project/pyttsx3/) - Motor de conversão de texto em fala (funciona offline).
*   [pySerial](https://pypi.org/project/pyserial/) - Para comunicação com placas Arduino / Portas COM.
*   esse projeto foi desenvolvido com auxilio de I.A

---

## 📦 Pré-requisitos e Instalação

### 1. Clonar ou Acessar a pasta do projeto
Abra o terminal na pasta raiz do projeto:
```bash
cd "C:\Users\seu usuario\Desktop\nome da pasta"

## estrutura do condigo
jarvis projeto/
│
├── .venv/               # Ambiente virtual com as dependências instaladas
├── jarvis/
│   └── main.py          # Arquivo principal de execução do Jarvis
└── README.md            # Documentação do projeto (este arquivo)
