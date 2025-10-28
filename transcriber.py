"""
Módulo para transcrição de áudio usando Whisper
"""
import os
import whisper
from datetime import datetime


def transcribe_audio(audio_path, output_dir, model_size="base", language="pt"):
    """
    Transcreve um arquivo de áudio usando Whisper

    Args:
        audio_path (str): Caminho do arquivo de áudio MP3
        output_dir (str): Diretório onde salvar a transcrição
        model_size (str): Tamanho do modelo Whisper (tiny, base, small, medium, large)
        language (str): Código do idioma (pt, en, es, etc.) - None para detecção automática

    Returns:
        tuple: (caminho do arquivo de transcrição, texto transcrito)
    """
    print(f"\n🎙️  Iniciando transcrição com Whisper...")
    print(f"📁 Arquivo: {audio_path}")
    print(f"🤖 Modelo: {model_size}")
    print(f"🌍 Idioma: {language if language else 'detecção automática'}")

    try:
        # Carregar modelo Whisper
        print(f"\n⏳ Carregando modelo Whisper '{model_size}'...")
        print("   (Primeira vez pode demorar para baixar o modelo)")
        model = whisper.load_model(model_size)
        print("✅ Modelo carregado!")

        # Transcrever
        print("\n🔄 Transcrevendo áudio... Isso pode levar alguns minutos.")

        # Configurar opções de transcrição
        transcribe_options = {
            "language": language if language else None,
            "task": "transcribe",
            "verbose": False
        }

        result = model.transcribe(audio_path, **transcribe_options)

        # Extrair texto
        transcription_text = result["text"].strip()
        detected_language = result.get("language", "desconhecido")

        print(f"\n✅ Transcrição concluída!")
        print(f"🌍 Idioma detectado: {detected_language}")
        print(f"📝 Caracteres transcritos: {len(transcription_text)}")

        # Salvar transcrição em arquivo TXT
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        txt_filename = f"transcricao_{timestamp}.txt"
        txt_path = os.path.join(output_dir, txt_filename)

        with open(txt_path, 'w', encoding='utf-8') as f:
            f.write("=" * 80 + "\n")
            f.write("TRANSCRIÇÃO DE ÁUDIO\n")
            f.write("=" * 80 + "\n\n")
            f.write(f"Data: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
            f.write(f"Arquivo de áudio: {os.path.basename(audio_path)}\n")
            f.write(f"Modelo Whisper: {model_size}\n")
            f.write(f"Idioma: {detected_language}\n")
            f.write("\n" + "=" * 80 + "\n")
            f.write("TEXTO TRANSCRITO\n")
            f.write("=" * 80 + "\n\n")
            f.write(transcription_text)
            f.write("\n\n" + "=" * 80 + "\n")

        print(f"💾 Transcrição salva em: {txt_path}")

        # Mostrar prévia do texto
        preview_length = 200
        if len(transcription_text) > preview_length:
            print(f"\n📄 Prévia do texto:")
            print(f"   {transcription_text[:preview_length]}...")
        else:
            print(f"\n📄 Texto completo:")
            print(f"   {transcription_text}")

        return txt_path, transcription_text

    except Exception as e:
        print(f"\n❌ Erro durante a transcrição: {str(e)}")
        raise


def get_available_models():
    """Retorna lista de modelos Whisper disponíveis"""
    return {
        "tiny": "Mais rápido, menor precisão (~1GB RAM)",
        "base": "Rápido, boa precisão (~1GB RAM)",
        "small": "Equilibrado (~2GB RAM)",
        "medium": "Alta precisão, mais lento (~5GB RAM)",
        "large": "Máxima precisão, muito lento (~10GB RAM)"
    }


if __name__ == "__main__":
    # Teste do módulo
    print("Modelos disponíveis:")
    for model, desc in get_available_models().items():
        print(f"  - {model}: {desc}")

    audio_file = input("\nDigite o caminho do arquivo de áudio: ")
    model_choice = input("Escolha o modelo (tiny/base/small/medium/large) [base]: ").strip() or "base"
    lang = input("Idioma (pt/en/es ou deixe vazio para auto-detectar) [pt]: ").strip() or "pt"
    output = input("Diretório de saída [./]: ").strip() or "./"

    try:
        txt_path, text = transcribe_audio(audio_file, output, model_choice, lang)
        print(f"\nSucesso! Transcrição salva em: {txt_path}")
    except Exception as e:
        print(f"Erro no teste: {e}")
