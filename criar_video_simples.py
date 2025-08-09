import os
import subprocess
import shutil
from PIL import Image, ImageDraw, ImageFont

def verificar_ffmpeg():
    """Verificar se FFmpeg está disponível"""
    # Tentar diferentes caminhos comuns
    caminhos_ffmpeg = [
        "ffmpeg",
        "C:\\ffmpeg\\bin\\ffmpeg.exe",
        "C:\\Program Files\\ffmpeg\\bin\\ffmpeg.exe",
        "C:\\Users\\macsa\\AppData\\Local\\Microsoft\\WinGet\\Packages\\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\\ffmpeg-7.1.1-full_build\\bin\\ffmpeg.exe"
    ]
    
    for caminho in caminhos_ffmpeg:
        try:
            result = subprocess.run([caminho, "-version"], capture_output=True, text=True)
            if result.returncode == 0:
                print(f"✅ FFmpeg encontrado em: {caminho}")
                return caminho
        except:
            continue
    
    return None

def criar_video_com_ffmpeg(caminho_ffmpeg):
    """Criar vídeo usando FFmpeg"""
    print("🎬 Criando vídeo com FFmpeg...")
    
    # Verificar se as imagens existem
    imagens = []
    for i in range(16):
        img_path = f"temp_images/slide_{i:03d}.png"
        if os.path.exists(img_path):
            imagens.append(img_path)
        else:
            print(f"⚠️ Imagem não encontrada: {img_path}")
    
    if not imagens:
        print("❌ Nenhuma imagem encontrada!")
        return False
    
    # Criar arquivo de lista
    with open("temp_images/video_list.txt", "w", encoding="utf-8") as f:
        for img in imagens:
            f.write(f"file '{img}'\n")
            f.write("duration 5\n")
        f.write(f"file '{imagens[-1]}'\n")
    
    # Comando FFmpeg
    cmd = [
        caminho_ffmpeg,
        "-f", "concat",
        "-safe", "0",
        "-i", "temp_images/video_list.txt",
        "-vsync", "vfr",
        "-pix_fmt", "yuv420p",
        "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2",
        "-r", "30",
        "-y",
        "videos/DataFlow_Analytics_Video.mp4"
    ]
    
    print(f"Executando: {' '.join(cmd)}")
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Vídeo criado com sucesso!")
            print("📁 Local: videos/DataFlow_Analytics_Video.mp4")
            return True
        else:
            print("❌ Erro ao criar vídeo:")
            print(result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def criar_instrucoes_manuais():
    """Criar instruções para criar vídeo manualmente"""
    print("\n📝 CRIANDO INSTRUÇÕES MANUAIS...")
    
    instrucoes = """
# 🎬 COMO CRIAR O VÍDEO MANUALMENTE

## 🥇 OPÇÃO 1: POWERPOINT (RECOMENDADA)

1. **Abra o PowerPoint**
2. **Crie uma nova apresentação**
3. **Para cada slide:**
   - Clique em "Inserir" → "Imagem"
   - Selecione as imagens da pasta 'temp_images/'
   - Ajuste para preencher todo o slide
4. **Configure transições:**
   - Selecione todos os slides
   - Vá em "Transições" → "Dissolver"
   - Configure "Após" com a duração de cada slide
5. **Exporte como vídeo:**
   - Arquivo → Exportar → Criar Vídeo
   - Resolução: 1920x1080
   - FPS: 30
   - Salve como MP4

## 🥈 OPÇÃO 2: CANVA (ONLINE GRATUITO)

1. Acesse: https://www.canva.com/
2. Crie uma nova apresentação
3. Faça upload das imagens da pasta 'temp_images/'
4. Configure transições automáticas
5. Exporte como vídeo MP4

## 🥉 OPÇÃO 3: WINDOWS MOVIE MAKER

1. Abra o Windows Movie Maker
2. Importe as imagens da pasta 'temp_images/'
3. Configure duração de 5 segundos cada
4. Adicione transições suaves
5. Exporte como MP4

## 📋 DURAÇÃO DOS SLIDES

- **Slides 1-2:** 4-3 segundos (introdução)
- **Slides 3-10:** 5 segundos (seções principais)
- **Slides 11-13:** 4 segundos (funcionalidades)
- **Slides 14-15:** 6-8 segundos (resultados/valor)
- **Slide 16:** 5 segundos (CTA final)

**Total: 78 segundos (1 minuto e 18 segundos)**

## 🎯 RESULTADO FINAL

- **Duração:** 1 minuto e 18 segundos
- **Qualidade:** Full HD (1920x1080)
- **Formato:** MP4 otimizado
- **Uso:** Portfolio, redes sociais, Fiverr

## 📁 ARQUIVOS PRONTOS

As imagens estão na pasta 'temp_images/' com os nomes:
- slide_000.png até slide_015.png

## 🚀 DICAS

- Use transições suaves (dissolver, fade)
- Mantenha consistência visual
- Evite transições muito chamativas
- Use música de fundo suave (opcional)
"""
    
    with open("COMO_CRIAR_VIDEO.txt", "w", encoding="utf-8") as f:
        f.write(instrucoes)
    
    print("✅ Instruções salvas em: COMO_CRIAR_VIDEO.txt")

def main():
    print("🎬 INICIANDO CRIAÇÃO DE VÍDEO...")
    
    # Criar pastas se não existirem
    if not os.path.exists('videos'):
        os.makedirs('videos')
    if not os.path.exists('temp_images'):
        os.makedirs('temp_images')
    
    # Verificar FFmpeg
    caminho_ffmpeg = verificar_ffmpeg()
    
    if caminho_ffmpeg:
        print("🎬 Tentando criar vídeo automaticamente...")
        sucesso = criar_video_com_ffmpeg(caminho_ffmpeg)
        
        if sucesso:
            print("🎉 Vídeo criado com sucesso!")
            return
        else:
            print("⚠️ Falha na criação automática. Criando instruções manuais...")
    else:
        print("❌ FFmpeg não encontrado. Criando instruções manuais...")
    
    # Criar instruções manuais
    criar_instrucoes_manuais()
    
    print("\n🎯 PRÓXIMOS PASSOS:")
    print("1. Abra o arquivo 'COMO_CRIAR_VIDEO.txt'")
    print("2. Siga as instruções do PowerPoint (mais fácil)")
    print("3. Use as imagens da pasta 'temp_images/'")
    print("4. Exporte como MP4 1920x1080")
    
    print("\n✨ Processo concluído!")
    print("📁 Verifique a pasta 'videos/' para o resultado final")

if __name__ == "__main__":
    main() 