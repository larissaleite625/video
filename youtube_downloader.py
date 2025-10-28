"""
Módulo para download de áudio de vídeos do YouTube
"""
import os
import re
from datetime import datetime
from pathlib import Path
import yt_dlp


def sanitize_filename(filename):
    """Remove caracteres inválidos do nome do arquivo"""
    # Remove caracteres especiais que podem causar problemas
    filename = re.sub(r'[<>:"/\\|?*]', '', filename)
    # Remove espaços extras
    filename = re.sub(r'\s+', ' ', filename)
    # Limita o tamanho do nome
    return filename[:200].strip()


def download_youtube_audio(youtube_url, output_base_dir="arquivos"):
    """
    Baixa o áudio de um vídeo do YouTube em formato MP3

    Args:
        youtube_url (str): URL do vídeo do YouTube
        output_base_dir (str): Diretório base para salvar os arquivos

    Returns:
        tuple: (caminho do arquivo MP3, título do vídeo, pasta de saída)
    """
    print(f"\n🎥 Baixando áudio do YouTube...")
    print(f"URL: {youtube_url}")

    # Criar diretório base se não existir
    Path(output_base_dir).mkdir(parents=True, exist_ok=True)

    # Configurar yt-dlp para obter informações do vídeo primeiro
    ydl_opts_info = {
        'quiet': True,
        'no_warnings': True,
    }

    try:
        # Obter informações do vídeo
        with yt_dlp.YoutubeDL(ydl_opts_info) as ydl:
            info = ydl.extract_info(youtube_url, download=False)
            video_title = info.get('title', 'video_sem_titulo')
            video_title = sanitize_filename(video_title)

        print(f"📹 Título: {video_title}")

        # Criar nome da pasta com título + data/hora
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        folder_name = f"{video_title}_{timestamp}"
        output_dir = os.path.join(output_base_dir, folder_name)
        Path(output_dir).mkdir(parents=True, exist_ok=True)

        print(f"📁 Pasta de saída: {output_dir}")

        # Configurar yt-dlp para download
        output_template = os.path.join(output_dir, 'audio.%(ext)s')
        ydl_opts = {
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'outtmpl': output_template,
            'quiet': False,
            'no_warnings': False,
            'progress_hooks': [lambda d: print(f"⏬ Progresso: {d.get('_percent_str', 'N/A')}", end='\r') if d['status'] == 'downloading' else None],
        }

        # Baixar o áudio
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([youtube_url])

        # Caminho do arquivo MP3
        mp3_path = os.path.join(output_dir, 'audio.mp3')

        if os.path.exists(mp3_path):
            file_size = os.path.getsize(mp3_path) / (1024 * 1024)  # MB
            print(f"\n✅ Áudio baixado com sucesso!")
            print(f"📦 Tamanho: {file_size:.2f} MB")
            print(f"💾 Local: {mp3_path}")
            return mp3_path, video_title, output_dir
        else:
            raise FileNotFoundError(f"Arquivo MP3 não encontrado em {mp3_path}")

    except Exception as e:
        print(f"\n❌ Erro ao baixar áudio: {str(e)}")
        raise


if __name__ == "__main__":
    # Teste do módulo
    test_url = input("Digite a URL do YouTube para teste: ")
    try:
        mp3_path, title, output_dir = download_youtube_audio(test_url)
        print(f"\nSucesso! Arquivo salvo em: {mp3_path}")
    except Exception as e:
        print(f"Erro no teste: {e}")
