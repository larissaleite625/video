# YouTube Audio Transcription & Summary Tool

Aplicativo Python que baixa áudio de vídeos do YouTube, transcreve usando Whisper e gera resumos detalhados usando LLMs (OpenAI, Gemini, Claude, DeepSeek).

## Funcionalidades

- **Download de Áudio**: Baixa áudio de vídeos do YouTube em formato MP3
- **Transcrição Automática**: Usa OpenAI Whisper para transcrever o áudio completo
- **Resumo Inteligente**: Gera resumos detalhados usando a LLM de sua escolha
- **Múltiplas LLMs**: Suporta OpenAI GPT, Google Gemini, Anthropic Claude e DeepSeek
- **Organização Automática**: Cria pastas com título do vídeo + data/hora

## Requisitos

- Python 3.8 ou superior
- FFmpeg (necessário para processamento de áudio)
- Pelo menos uma chave de API de LLM

### Instalar FFmpeg

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

**Windows:**
Baixe de https://ffmpeg.org/download.html e adicione ao PATH

## Instalação

1. **Clone o repositório:**
```bash
git clone <url-do-repositorio>
cd video
```

2. **Crie um ambiente virtual (recomendado):**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

3. **Instale as dependências:**
```bash
pip install -r requirements.txt
```

4. **Configure as chaves de API:**
```bash
cp .env.example .env
```

Edite o arquivo `.env` e adicione suas chaves de API:

```env
# Escolha pelo menos uma das opções abaixo:

# OpenAI (GPT-4, GPT-3.5)
OPENAI_API_KEY=sk-...

# Google Gemini
GEMINI_API_KEY=...

# Anthropic Claude
ANTHROPIC_API_KEY=sk-ant-...

# DeepSeek
DEEPSEEK_API_KEY=sk-...
```

### Como obter as chaves de API

- **OpenAI**: https://platform.openai.com/api-keys
- **Google Gemini**: https://makersuite.google.com/app/apikey
- **Anthropic Claude**: https://console.anthropic.com/
- **DeepSeek**: https://platform.deepseek.com/

## Uso

Execute o aplicativo:

```bash
python main.py
```

O aplicativo irá guiá-lo através de 4 etapas:

1. **Seleção da LLM**: Escolha qual LLM usar para gerar o resumo
2. **Seleção do Modelo Whisper**: Escolha o modelo de transcrição
3. **Download do Áudio**: Insira a URL do YouTube
4. **Transcrição e Resumo**: Processamento automático

### Modelos Whisper Disponíveis

- **tiny**: Mais rápido, menor precisão (~1GB RAM)
- **base**: Rápido, boa precisão (~1GB RAM) - **Recomendado**
- **small**: Equilibrado (~2GB RAM)
- **medium**: Alta precisão, mais lento (~5GB RAM)
- **large**: Máxima precisão, muito lento (~10GB RAM)

## Estrutura de Arquivos

Após a execução, os arquivos serão salvos em:

```
arquivos/
└── TituloDoVideo_20240101_123456/
    ├── audio.mp3                    # Áudio baixado
    ├── transcricao_20240101_123456.txt  # Transcrição completa
    └── resumo_openai_20240101_123456.txt  # Resumo gerado
```

## Exemplos

### Exemplo 1: Usando OpenAI GPT-4

```bash
$ python main.py

🎥 YOUTUBE AUDIO TRANSCRIPTION & SUMMARY TOOL

ETAPA 1/4: Configuração da LLM
🤖 LLMS DISPONÍVEIS:
  1. OPENAI: OpenAI GPT-4/GPT-3.5
  2. GEMINI: Google Gemini

Escolha a LLM: 1

ETAPA 2/4: Configuração do Whisper
Escolha o modelo: base

ETAPA 3/4: Download do Áudio
Digite a URL do vídeo: https://www.youtube.com/watch?v=...

[Processamento...]

✅ Tudo pronto! Confira os arquivos na pasta acima.
```

## Módulos Independentes

Cada módulo pode ser usado separadamente:

### youtube_downloader.py

```python
from youtube_downloader import download_youtube_audio

mp3_path, title, output_dir = download_youtube_audio("https://youtube.com/...")
```

### transcriber.py

```python
from transcriber import transcribe_audio

txt_path, text = transcribe_audio("audio.mp3", "./output", model_size="base")
```

### llm_summarizer.py

```python
from llm_summarizer import LLMSummarizer

summarizer = LLMSummarizer()
summary_path, summary = summarizer.summarize(text, "openai", "./output")
```

## Solução de Problemas

### Erro: "OPENAI_API_KEY não configurada"

Certifique-se de que o arquivo `.env` existe e contém suas chaves de API.

### Erro ao baixar do YouTube

- Verifique se a URL está correta
- Alguns vídeos podem ter restrições de download
- Atualize o yt-dlp: `pip install -U yt-dlp`

### Erro de memória com Whisper

Use um modelo menor (tiny ou base) se estiver com pouca memória RAM.

### FFmpeg não encontrado

Certifique-se de que o FFmpeg está instalado e no PATH do sistema.

## Requisitos de Sistema

### Mínimo
- 4GB RAM
- 2GB espaço em disco
- Conexão com internet

### Recomendado
- 8GB RAM ou mais
- 5GB espaço em disco
- Conexão rápida com internet

## Limitações

- Vídeos muito longos (>2h) podem levar muito tempo para transcrever
- Qualidade da transcrição depende da qualidade do áudio
- Custos de API variam de acordo com a LLM escolhida

## Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:

- Reportar bugs
- Sugerir novas funcionalidades
- Melhorar a documentação
- Enviar pull requests

## Licença

MIT License

## Autor

Desenvolvido com IA Claude Code

## Changelog

### v1.0.0 (2024)
- Versão inicial
- Suporte para OpenAI, Gemini, Claude e DeepSeek
- Download de áudio do YouTube
- Transcrição com Whisper
- Geração de resumos detalhados
