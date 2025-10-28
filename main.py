#!/usr/bin/env python3
"""
YouTube Audio Transcription & Summary Tool

Este aplicativo baixa o áudio de vídeos do YouTube, transcreve usando Whisper
e gera resumos detalhados usando diferentes LLMs (OpenAI, Gemini, Claude, DeepSeek)
"""
import sys
import os
from dotenv import load_dotenv

# Importar módulos do projeto
from youtube_downloader import download_youtube_audio
from transcriber import transcribe_audio, get_available_models
from llm_summarizer import LLMSummarizer


def print_header():
    """Exibe o cabeçalho do aplicativo"""
    print("\n" + "=" * 80)
    print("🎥 YOUTUBE AUDIO TRANSCRIPTION & SUMMARY TOOL")
    print("=" * 80)
    print("\nEste aplicativo:")
    print("  1️⃣  Baixa o áudio de um vídeo do YouTube")
    print("  2️⃣  Transcreve o áudio usando Whisper")
    print("  3️⃣  Gera um resumo detalhado usando LLM de sua escolha")
    print("\n" + "=" * 80 + "\n")


def select_llm(summarizer):
    """
    Permite ao usuário selecionar a LLM

    Args:
        summarizer (LLMSummarizer): Instância do summarizer

    Returns:
        str: LLM escolhida
    """
    available_llms = summarizer.get_available_llms()

    if not available_llms:
        print("\n❌ ERRO: Nenhuma LLM configurada!")
        print("\nPara usar este aplicativo, você precisa configurar pelo menos uma API key.")
        print("Siga estes passos:")
        print("  1. Copie o arquivo .env.example para .env")
        print("  2. Adicione suas chaves de API no arquivo .env")
        print("  3. Execute o aplicativo novamente")
        print("\nLLMs suportadas:")
        print("  - OpenAI (GPT-4/GPT-3.5)")
        print("  - Google Gemini")
        print("  - Anthropic Claude")
        print("  - DeepSeek")
        sys.exit(1)

    print("\n🤖 LLMS DISPONÍVEIS:")
    print("-" * 80)
    for i, (key, name) in enumerate(available_llms.items(), 1):
        print(f"  {i}. {key.upper()}: {name}")
    print("-" * 80)

    while True:
        choice = input("\nEscolha a LLM (digite o nome ou número): ").strip().lower()

        # Verificar se é número
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(available_llms):
                return list(available_llms.keys())[idx]

        # Verificar se é nome
        if choice in available_llms:
            return choice

        print("❌ Opção inválida. Tente novamente.")


def select_whisper_model():
    """
    Permite ao usuário selecionar o modelo Whisper

    Returns:
        str: Modelo escolhido
    """
    models = get_available_models()

    print("\n🎙️  MODELOS WHISPER DISPONÍVEIS:")
    print("-" * 80)
    for i, (model, description) in enumerate(models.items(), 1):
        print(f"  {i}. {model.upper()}: {description}")
    print("-" * 80)
    print("\n💡 Recomendação: 'base' para a maioria dos casos")

    while True:
        choice = input("\nEscolha o modelo (digite o nome ou número) [base]: ").strip().lower()

        # Se vazio, usar base
        if not choice:
            return "base"

        # Verificar se é número
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(models):
                return list(models.keys())[idx]

        # Verificar se é nome
        if choice in models:
            return choice

        print("❌ Opção inválida. Tente novamente.")


def get_youtube_url():
    """
    Solicita e valida URL do YouTube

    Returns:
        str: URL do YouTube
    """
    print("\n📺 LINK DO YOUTUBE:")
    print("-" * 80)

    while True:
        url = input("Digite a URL do vídeo do YouTube: ").strip()

        if not url:
            print("❌ URL não pode ser vazia. Tente novamente.")
            continue

        # Validação básica
        if "youtube.com" in url or "youtu.be" in url:
            return url

        print("❌ URL inválida. Digite uma URL válida do YouTube.")


def main():
    """Função principal do aplicativo"""
    try:
        # Carregar variáveis de ambiente
        load_dotenv()

        # Exibir cabeçalho
        print_header()

        # Inicializar summarizer
        summarizer = LLMSummarizer()

        # Etapa 1: Selecionar LLM
        print("ETAPA 1/4: Configuração da LLM")
        llm_choice = select_llm(summarizer)
        print(f"\n✅ LLM selecionada: {llm_choice.upper()}")

        # Etapa 2: Selecionar modelo Whisper
        print("\n" + "=" * 80)
        print("ETAPA 2/4: Configuração do Whisper")
        whisper_model = select_whisper_model()
        print(f"\n✅ Modelo Whisper selecionado: {whisper_model.upper()}")

        # Etapa 3: Obter URL do YouTube
        print("\n" + "=" * 80)
        print("ETAPA 3/4: Download do Áudio")
        youtube_url = get_youtube_url()

        # Download do áudio
        print("\n🚀 Iniciando processo...\n")
        mp3_path, video_title, output_dir = download_youtube_audio(youtube_url)

        # Etapa 4: Transcrição
        print("\n" + "=" * 80)
        print("ETAPA 4/4: Transcrição e Resumo")
        print("=" * 80)

        # Perguntar idioma para transcrição
        language = input("\nIdioma do vídeo (pt/en/es ou vazio para auto-detectar) [pt]: ").strip() or "pt"

        txt_path, transcription_text = transcribe_audio(
            mp3_path,
            output_dir,
            model_size=whisper_model,
            language=language
        )

        # Gerar resumo
        summary_path, summary_text = summarizer.summarize(
            transcription_text,
            llm_choice,
            output_dir
        )

        # Resumo final
        print("\n" + "=" * 80)
        print("✨ PROCESSO CONCLUÍDO COM SUCESSO!")
        print("=" * 80)
        print(f"\n📁 Pasta de saída: {output_dir}")
        print(f"\n📄 Arquivos gerados:")
        print(f"  🎵 Áudio: {os.path.basename(mp3_path)}")
        print(f"  📝 Transcrição: {os.path.basename(txt_path)}")
        print(f"  📋 Resumo: {os.path.basename(summary_path)}")
        print("\n" + "=" * 80)

        print("\n✅ Tudo pronto! Confira os arquivos na pasta acima.")

    except KeyboardInterrupt:
        print("\n\n⚠️  Operação cancelada pelo usuário.")
        sys.exit(0)

    except Exception as e:
        print(f"\n\n❌ ERRO: {str(e)}")
        print("\nPara mais detalhes, verifique:")
        print("  - Se as chaves de API estão configuradas corretamente no .env")
        print("  - Se todas as dependências estão instaladas (pip install -r requirements.txt)")
        print("  - Se a URL do YouTube é válida")
        sys.exit(1)


if __name__ == "__main__":
    main()
