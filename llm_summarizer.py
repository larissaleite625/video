"""
Módulo para gerar resumos usando diferentes LLMs
"""
import os
from datetime import datetime
from dotenv import load_dotenv

# Importar bibliotecas das LLMs
try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

try:
    import google.generativeai as genai
except ImportError:
    genai = None

try:
    from anthropic import Anthropic
except ImportError:
    Anthropic = None


class LLMSummarizer:
    """Classe para gerar resumos usando diferentes LLMs"""

    def __init__(self):
        """Inicializa o summarizer carregando as variáveis de ambiente"""
        load_dotenv()
        self.openai_key = os.getenv("OPENAI_API_KEY")
        self.gemini_key = os.getenv("GEMINI_API_KEY")
        self.anthropic_key = os.getenv("ANTHROPIC_API_KEY")
        self.deepseek_key = os.getenv("DEEPSEEK_API_KEY")

    def get_available_llms(self):
        """Retorna dicionário com LLMs disponíveis"""
        available = {}

        if self.openai_key and OpenAI:
            available["openai"] = "OpenAI GPT-4/GPT-3.5"

        if self.gemini_key and genai:
            available["gemini"] = "Google Gemini"

        if self.anthropic_key and Anthropic:
            available["claude"] = "Anthropic Claude"

        if self.deepseek_key and OpenAI:
            available["deepseek"] = "DeepSeek"

        return available

    def _create_summary_prompt(self, transcription):
        """Cria o prompt para gerar o resumo"""
        prompt = f"""Você é um assistente especializado em criar resumos detalhados e bem estruturados.

Analise a transcrição abaixo e crie um resumo DETALHADO seguindo estas diretrizes:

1. **Visão Geral**: Faça um breve resumo (2-3 parágrafos) do tema principal
2. **Tópicos Principais**: Liste e desenvolva os principais tópicos abordados
3. **Pontos-Chave**: Destaque os insights, dados e informações mais importantes
4. **Conclusões**: Resuma as principais conclusões ou mensagens finais

Organize o resumo de forma clara com títulos e subtítulos. Seja completo e detalhado.

TRANSCRIÇÃO:
{transcription}

RESUMO DETALHADO:"""
        return prompt

    def summarize_with_openai(self, transcription, model="gpt-4-turbo-preview"):
        """Gera resumo usando OpenAI"""
        if not self.openai_key:
            raise ValueError("OPENAI_API_KEY não configurada no .env")

        if not OpenAI:
            raise ImportError("Biblioteca openai não instalada. Execute: pip install openai")

        print(f"\n🤖 Gerando resumo com OpenAI ({model})...")

        client = OpenAI(api_key=self.openai_key)
        prompt = self._create_summary_prompt(transcription)

        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "Você é um assistente especializado em criar resumos detalhados e bem estruturados."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=4000
        )

        summary = response.choices[0].message.content
        return summary

    def summarize_with_gemini(self, transcription, model="gemini-pro"):
        """Gera resumo usando Google Gemini"""
        if not self.gemini_key:
            raise ValueError("GEMINI_API_KEY não configurada no .env")

        if not genai:
            raise ImportError("Biblioteca google-generativeai não instalada. Execute: pip install google-generativeai")

        print(f"\n🤖 Gerando resumo com Google Gemini ({model})...")

        genai.configure(api_key=self.gemini_key)
        model_instance = genai.GenerativeModel(model)

        prompt = self._create_summary_prompt(transcription)
        response = model_instance.generate_content(prompt)

        summary = response.text
        return summary

    def summarize_with_claude(self, transcription, model="claude-3-opus-20240229"):
        """Gera resumo usando Anthropic Claude"""
        if not self.anthropic_key:
            raise ValueError("ANTHROPIC_API_KEY não configurada no .env")

        if not Anthropic:
            raise ImportError("Biblioteca anthropic não instalada. Execute: pip install anthropic")

        print(f"\n🤖 Gerando resumo com Anthropic Claude ({model})...")

        client = Anthropic(api_key=self.anthropic_key)
        prompt = self._create_summary_prompt(transcription)

        response = client.messages.create(
            model=model,
            max_tokens=4000,
            temperature=0.7,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        summary = response.content[0].text
        return summary

    def summarize_with_deepseek(self, transcription, model="deepseek-chat"):
        """Gera resumo usando DeepSeek (via API compatível com OpenAI)"""
        if not self.deepseek_key:
            raise ValueError("DEEPSEEK_API_KEY não configurada no .env")

        if not OpenAI:
            raise ImportError("Biblioteca openai não instalada. Execute: pip install openai")

        print(f"\n🤖 Gerando resumo com DeepSeek ({model})...")

        # DeepSeek usa API compatível com OpenAI
        client = OpenAI(
            api_key=self.deepseek_key,
            base_url="https://api.deepseek.com"
        )

        prompt = self._create_summary_prompt(transcription)

        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "Você é um assistente especializado em criar resumos detalhados e bem estruturados."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=4000
        )

        summary = response.choices[0].message.content
        return summary

    def summarize(self, transcription, llm_choice, output_dir):
        """
        Gera resumo usando a LLM escolhida

        Args:
            transcription (str): Texto transcrito
            llm_choice (str): LLM escolhida (openai, gemini, claude, deepseek)
            output_dir (str): Diretório onde salvar o resumo

        Returns:
            tuple: (caminho do arquivo de resumo, texto do resumo)
        """
        try:
            # Gerar resumo com a LLM escolhida
            if llm_choice == "openai":
                summary = self.summarize_with_openai(transcription)
            elif llm_choice == "gemini":
                summary = self.summarize_with_gemini(transcription)
            elif llm_choice == "claude":
                summary = self.summarize_with_claude(transcription)
            elif llm_choice == "deepseek":
                summary = self.summarize_with_deepseek(transcription)
            else:
                raise ValueError(f"LLM não reconhecida: {llm_choice}")

            print(f"\n✅ Resumo gerado com sucesso!")
            print(f"📝 Caracteres no resumo: {len(summary)}")

            # Salvar resumo em arquivo
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            summary_filename = f"resumo_{llm_choice}_{timestamp}.txt"
            summary_path = os.path.join(output_dir, summary_filename)

            with open(summary_path, 'w', encoding='utf-8') as f:
                f.write("=" * 80 + "\n")
                f.write("RESUMO DETALHADO\n")
                f.write("=" * 80 + "\n\n")
                f.write(f"Data: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
                f.write(f"LLM utilizada: {llm_choice}\n")
                f.write(f"Caracteres da transcrição: {len(transcription)}\n")
                f.write("\n" + "=" * 80 + "\n\n")
                f.write(summary)
                f.write("\n\n" + "=" * 80 + "\n")

            print(f"💾 Resumo salvo em: {summary_path}")

            # Mostrar prévia
            preview_length = 300
            if len(summary) > preview_length:
                print(f"\n📄 Prévia do resumo:")
                print(f"   {summary[:preview_length]}...")
            else:
                print(f"\n📄 Resumo completo:")
                print(f"   {summary}")

            return summary_path, summary

        except Exception as e:
            print(f"\n❌ Erro ao gerar resumo: {str(e)}")
            raise


if __name__ == "__main__":
    # Teste do módulo
    summarizer = LLMSummarizer()

    available = summarizer.get_available_llms()
    if not available:
        print("❌ Nenhuma LLM configurada! Configure as chaves no arquivo .env")
        exit(1)

    print("LLMs disponíveis:")
    for key, name in available.items():
        print(f"  - {key}: {name}")

    llm = input("\nEscolha a LLM: ").strip().lower()
    text = input("Digite o texto para resumir: ")
    output = input("Diretório de saída [./]: ").strip() or "./"

    try:
        summary_path, summary = summarizer.summarize(text, llm, output)
        print(f"\nSucesso! Resumo salvo em: {summary_path}")
    except Exception as e:
        print(f"Erro no teste: {e}")
