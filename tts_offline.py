import sys
import subprocess
import os

# ==============================
# 1️⃣ Instalar dependência automaticamente
# ==============================
def instalar_dependencias():
    pacotes = ["gtts"]
    for pacote in pacotes:
        try:
            __import__(pacote)
        except ImportError:
            print(f"📦 Instalando dependência: {pacote}")
            subprocess.check_call([sys.executable, "-m", "pip", "install", pacote])

instalar_dependencias()

# ==============================
# 2️⃣ Importar biblioteca
# ==============================
from gtts import gTTS

# ==============================
# 3️⃣ Função principal
# ==============================
def gerar_audio_ptbr(texto, arquivo_saida="voz_ptbr.mp3"):
    print("🎙️ Gerando fala em português do Brasil...")
    tts = gTTS(text=texto, lang="pt-br")
    tts.save(arquivo_saida)
    print(f"✅ Áudio salvo como: {arquivo_saida}")

    # Tocar o áudio automaticamente (Windows / Linux / macOS)
    try:
        if os.name == "nt":  # Windows
            os.system(f"start {arquivo_saida}")
        elif os.name == "posix":  # Linux/macOS
            os.system(f"xdg-open {arquivo_saida}" if sys.platform != "darwin" else f"open {arquivo_saida}")
    except Exception:
        print("⚠️ Não foi possível reproduzir o áudio automaticamente.")

# ==============================
# 4️⃣ Executar
# ==============================
if __name__ == "__main__":
    texto = input("Digite o texto que deseja converter em fala (pt-BR): ").strip()
    if texto:
        gerar_audio_ptbr(texto)
    else:
        print("❌ Nenhum texto digitado.")
