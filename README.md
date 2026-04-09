# Lyrics Prompter

Uma aplicação Desktop simples para exibir letras de músicas como um prompter, feita em Python com a biblioteca Tkinter. Ideal para cantores que precisam acompanhar letras durante ensaios, treinos ou apresentações.

## 🚀 Funcionalidades
- Interface minimalista em tela cheia (fundo preto).
- Letras que você já cantou mudam de cor para facilitar a leitura.
- A linha atual ganha destaque no centro da tela.
- Opção para reprodução **Manual** ou **Automática** (Autoplay).
- Controle individual de **velocidade de animação** e **duração de tempo** por linha da música.

## 📦 Requisitos
- **Python 3** instalado na sua máquina (geralmente o Tkinter já vem embutido por padrão na instalação do Python).

## 🏃 Como executar
1. Abra o terminal.
2. Navegue até a pasta do projeto ou rode diretamente:
   ```bash
   python main.py
   ```
   *(Substitua `main.py` pelo caminho completo do arquivo, caso não esteja na mesma pasta)*

## 🎮 Controles de Uso
A aplicação rodará em tela cheia. Você pode controlar a rolagem das letras da seguinte forma:
- `Espaço`, `Enter`, `Seta para Baixo` ou `Seta para a Direita`: **Avança** para a próxima linha manualmente.
- `Seta para Cima` ou `Seta para a Esquerda`: **Volta** para a linha anterior.
- `P`: Ativa / Desativa o modo **Autoplay** (reprodução automática com base no tempo configurado).
- `Esc`: **Sai** do aplicativo.

## ⚙️ Como usar seu próprio arquivo de Letras (.txt)
Agora o aplicativo suporta a leitura dinâmica de arquivos `.txt`.

Quando iniciar o `main.py`, uma janela vai se abrir para você escolher um arquivo `.txt` que contém a letra. Como alternativa, você pode rodar o comando já passando o arquivo:
```bash
python main.py minha_musica.txt
```

### Formato do Arquivo
Dentro do arquivo de texto, cada linha lida será mostrada na tela de projeção.
Se você quiser ter mais controle sobre a duração do "Autoplay" de cada frase e a velocidade de transição da letra subindo, você pode opcionalmente formatar usando o caractere `|`.

Exemplo simples (`minha_musica.txt`):
```text
Prepare-se
O refrão vai começar
```

Exemplo avançado (Texto | Velocidade | Tempo em milissegundos):
```text
Minha música aqui|0.1|3000
Refrão mais animado e rápido|0.3|2000
```
- **Velocidade**: Padrão é `0.1`. Quanto maior, mais rápido a letra corre para o centro da tela.
- **Milissegundos**: Padrão é `3000`. Define o tempo que a letra fica parada na tela quando a reprodução automática (tecla `P`) estiver rodando.

## 🔨 Como Gerar o Executável (.exe)
Caso queira compartilhar a aplicação com outras pessoas sem que elas precisem instalar o Python, você pode transformá-la em um executável!

1. Instale a biblioteca `pyinstaller`:
   ```bash
   pip install pyinstaller
   ```
2. Na pasta do projeto, rode o comando abaixo para gerar um arquivo `.exe` único e sem a janela preta do terminal:
   ```bash
   pyinstaller --noconsole --onefile main.py
   ```
3. Aguarde o processo finalizar. O seu arquivo executável (chamado `main.exe`) estará pronto e salvo dentro da subpasta `dist/` que foi criada! Você pode copiar e enviar esse `.exe` para qualquer computador.

Divirta-se cantando! 🎤
