import os
import subprocess
from PIL import Image, ImageDraw, ImageFont

def criar_imagens_faltantes():
    """Criar imagens de texto que estão faltando"""
    print("🎨 Criando imagens de texto...")
    
    # Lista de slides com texto
    slides_texto = [
        {
            "texto": "DataFlow Analytics\nLanding Page Profissional",
            "cor": "#FFD700",
            "tamanho": 80
        },
        {
            "texto": "Análise de Dados em Tempo Real\ncom IA Preditiva",
            "cor": "#00d4ff", 
            "tamanho": 70
        },
        {
            "texto": "Recursos Avançados\n\n• IA Preditiva\n• Gráficos Interativos\n• Alertas Inteligentes",
            "cor": "#FFD700",
            "tamanho": 60
        },
        {
            "texto": "Benefícios Comprovados\n\n• +40% Aumento na Receita\n• 85% Redução no Tempo\n• 500+ Empresas Atendidas",
            "cor": "#10b981",
            "tamanho": 55
        },
        {
            "texto": "Dashboard em Tempo Real\n\nVisualize métricas e gráficos\ndinâmicos com dados atualizados",
            "cor": "#FFD700",
            "tamanho": 60
        },
        {
            "texto": "Depoimentos de Clientes\n\n\"Aumentamos nossa eficiência em 300%\ne reduzimos custos em 40%\"",
            "cor": "#8b5cf6",
            "tamanho": 55
        },
        {
            "texto": "Planos e Preços\n\nStarter: R$ 99/mês\nProfessional: R$ 299/mês\nEnterprise: R$ 999/mês",
            "cor": "#FFD700",
            "tamanho": 55
        },
        {
            "texto": "Perguntas Frequentes\n\n• Como funciona a integração?\n• Qual o tempo de implementação?\n• Posso cancelar a qualquer momento?",
            "cor": "#FFD700",
            "tamanho": 55
        },
        {
            "texto": "Fale Conosco\n\nPronto para transformar seus dados\nem resultados? Entre em contato!",
            "cor": "#00d4ff",
            "tamanho": 60
        },
        {
            "texto": "Menu de Navegação\n\nNavegação intuitiva com\n8 seções organizadas",
            "cor": "#FFD700",
            "tamanho": 60
        },
        {
            "texto": "Lead Magnet\n\nGuia gratuito:\n\"Como Transformar Dados em Resultados\"",
            "cor": "#10b981",
            "tamanho": 55
        },
        {
            "texto": "Design Responsivo\n\nPerfeito em todos os dispositivos:\nDesktop, Tablet e Mobile",
            "cor": "#8b5cf6",
            "tamanho": 55
        }
    ]
    
    for i, slide in enumerate(slides_texto):
        criar_imagem_texto(slide["texto"], f"temp_images/slide_{i+2:03d}.png", slide["cor"], slide["tamanho"])

def criar_imagem_texto(texto, caminho, cor="#FFD700", tamanho=70):
    """Criar imagem com texto centralizado"""
    # Criar imagem
    img = Image.new('RGB', (1920, 1080), '#0a0a0a')
    draw = ImageDraw.Draw(img)
    
    # Tentar carregar fonte
    try:
        font = ImageFont.truetype("arial.ttf", tamanho)
    except:
        font = ImageFont.load_default()
    
    # Quebrar texto em linhas
    linhas = texto.split('\n')
    
    # Calcular posição central
    y_total = 0
    alturas_linhas = []
    
    for linha in linhas:
        bbox = draw.textbbox((0, 0), linha, font=font)
        altura = bbox[3] - bbox[1]
        alturas_linhas.append(altura)
        y_total += altura
    
    y_inicio = (1080 - y_total) // 2
    y_atual = y_inicio
    
    # Desenhar cada linha
    for i, linha in enumerate(linhas):
        bbox = draw.textbbox((0, 0), linha, font=font)
        largura = bbox[2] - bbox[0]
        x = (1920 - largura) // 2
        
        draw.text((x, y_atual), linha, fill=cor, font=font)
        y_atual += alturas_linhas[i] + 20  # Espaçamento entre linhas
    
    # Salvar
    img.save(caminho)
    print(f"✅ Criado: {caminho}")

def criar_video():
    """Criar vídeo usando FFmpeg"""
    print("🎬 Criando vídeo da landing page...")
    
    # Caminho do FFmpeg instalado
    ffmpeg_path = r"C:\Users\macsa\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-7.1.1-full_build\bin\ffmpeg.exe"
    
    # Verificar se o caminho existe
    if not os.path.exists(ffmpeg_path):
        print("❌ FFmpeg não encontrado no caminho esperado")
        return False
    
    # Obter caminho absoluto do diretório atual
    diretorio_atual = os.getcwd()
    
    # Verificar se as imagens existem
    imagens = []
    for i in range(16):
        img_path = os.path.join(diretorio_atual, f"temp_images/slide_{i:03d}.png")
        if os.path.exists(img_path):
            imagens.append(img_path)
        else:
            print(f"⚠️ Imagem não encontrada: {img_path}")
    
    if not imagens:
        print("❌ Nenhuma imagem encontrada!")
        return False
    
    print(f"📸 Encontradas {len(imagens)} imagens")
    
    # Criar arquivo de lista para FFmpeg com caminhos absolutos
    lista_path = os.path.join(diretorio_atual, "temp_images/video_final.txt")
    with open(lista_path, "w", encoding="utf-8") as f:
        for img in imagens:
            f.write(f"file '{img}'\n")
            f.write("duration 5\n")
        f.write(f"file '{imagens[-1]}'\n")
    
    # Caminho de saída
    output_path = os.path.join(diretorio_atual, "videos/DataFlow_Landing_Page_Video.mp4")
    
    # Comando FFmpeg
    cmd = [
        ffmpeg_path,
        "-f", "concat",
        "-safe", "0",
        "-i", lista_path,
        "-vsync", "vfr",
        "-pix_fmt", "yuv420p",
        "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2",
        "-r", "30",
        "-y",
        output_path
    ]
    
    print("🎬 Executando FFmpeg...")
    print(f"Comando: {' '.join(cmd)}")
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Vídeo criado com sucesso!")
            print(f"📁 Local: {output_path}")
            
            # Calcular duração
            duracao_total = len(imagens) * 5
            print(f"⏱️ Duração: {duracao_total} segundos ({duracao_total//60}min {duracao_total%60}s)")
            print(f"📊 Resolução: 1920x1080 (Full HD)")
            print(f"🎬 FPS: 30")
            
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
    print("🎬 INICIANDO CRIAÇÃO DO VÍDEO DA LANDING PAGE...")
    
    # Criar pastas se não existirem
    if not os.path.exists('videos'):
        os.makedirs('videos')
    if not os.path.exists('temp_images'):
        os.makedirs('temp_images')
    
    # Criar imagens faltantes
    criar_imagens_faltantes()
    
    # Criar vídeo
    sucesso = criar_video()
    
    if sucesso:
        print("\n🎉 VÍDEO CRIADO COM SUCESSO!")
        print("📁 Arquivo: videos/DataFlow_Landing_Page_Video.mp4")
        print("🎯 Use este vídeo para:")
        print("   • Portfolio pessoal")
        print("   • Demonstração no Fiverr")
        print("   • Redes sociais")
        print("   • Apresentações para clientes")
    else:
        print("\n⚠️ Falha na criação automática")
        criar_instrucoes_manuais()
        print("🥇 Método recomendado: PowerPoint")
        print("📝 Instruções detalhadas em: COMO_CRIAR_VIDEO.txt")
    
    print("\n✨ Processo concluído!")

if __name__ == "__main__":
    main() 