import os
import subprocess
import json
from PIL import Image, ImageDraw, ImageFont

def create_text_image(text, output_path, width=1920, height=1080, fontsize=80, color='#FFD700', bg_color='#0a0a0a'):
    """Criar imagem de texto para o vídeo"""
    # Criar imagem
    img = Image.new('RGB', (width, height), bg_color)
    draw = ImageDraw.Draw(img)
    
    # Tentar carregar fonte
    try:
        font = ImageFont.truetype("arial.ttf", fontsize)
    except:
        font = ImageFont.load_default()
    
    # Quebrar texto em linhas
    lines = text.split('\n')
    
    # Calcular posição central
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    x = (width - text_width) // 2
    y = (height - text_height) // 2
    
    # Desenhar texto
    draw.text((x, y), text, fill=color, font=font)
    
    # Salvar
    img.save(output_path)
    print(f"✅ Criado: {output_path}")

def create_video_with_ffmpeg():
    """Criar vídeo usando ffmpeg"""
    
    # Criar pastas
    if not os.path.exists('videos'):
        os.makedirs('videos')
    if not os.path.exists('temp_images'):
        os.makedirs('temp_images')
    
    print("🎬 Criando vídeo de apresentação com FFmpeg...")
    
    # Lista de slides
    slides = [
        {
            "type": "text",
            "text": "DataFlow Analytics\nLanding Page Profissional",
            "duration": 4,
            "color": "#FFD700",
            "fontsize": 80
        },
        {
            "type": "text", 
            "text": "Análise de Dados em Tempo Real\ncom IA Preditiva",
            "duration": 3,
            "color": "#00d4ff",
            "fontsize": 70
        },
        {
            "type": "image",
            "source": "gig_images/01-hero-section-gig.png",
            "duration": 5
        },
        {
            "type": "image",
            "source": "gig_images/02-features-section-gig.png", 
            "duration": 5
        },
        {
            "type": "image",
            "source": "gig_images/03-benefits-section-gig.png",
            "duration": 5
        },
        {
            "type": "image", 
            "source": "gig_images/04-dashboard-section-gig.png",
            "duration": 5
        },
        {
            "type": "image",
            "source": "gig_images/05-testimonials-section-gig.png",
            "duration": 5
        },
        {
            "type": "image",
            "source": "gig_images/06-pricing-section-gig.png",
            "duration": 5
        },
        {
            "type": "image",
            "source": "gig_images/07-faq-section-gig.png",
            "duration": 5
        },
        {
            "type": "image",
            "source": "gig_images/08-contact-section-gig.png",
            "duration": 5
        },
        {
            "type": "image",
            "source": "gig_images/09-navigation-menu-gig.png",
            "duration": 4
        },
        {
            "type": "image",
            "source": "gig_images/10-lead-magnet-gig.png",
            "duration": 4
        },
        {
            "type": "image",
            "source": "gig_images/11-responsive-mobile-gig.png",
            "duration": 4
        },
        {
            "type": "text",
            "text": "Resultados Esperados:\n\n+40% mais cliques\n+60% mais conversões\n+80% mais confiança\n+100% mais profissionalismo",
            "duration": 6,
            "color": "#10b981",
            "fontsize": 60
        },
        {
            "type": "text",
            "text": "Valor de Mercado:\n\nPacote Básico: R$ 8.000 - R$ 12.000\nPacote Profissional: R$ 15.000 - R$ 20.000\nPacote Enterprise: R$ 20.000 - R$ 25.000",
            "duration": 8,
            "color": "#FFD700",
            "fontsize": 55
        },
        {
            "type": "text",
            "text": "Pronto para Dominar o Fiverr?\n\nUse esta landing page profissional\ne transforme seus dados em resultados!",
            "duration": 5,
            "color": "#FFD700",
            "fontsize": 70
        }
    ]
    
    # Criar imagens temporárias
    image_files = []
    durations = []
    
    for i, slide in enumerate(slides):
        if slide["type"] == "text":
            # Criar imagem de texto
            output_path = f"temp_images/slide_{i:03d}.png"
            create_text_image(
                slide["text"], 
                output_path,
                color=slide["color"],
                fontsize=slide["fontsize"]
            )
            image_files.append(output_path)
            durations.append(slide["duration"])
        elif slide["type"] == "image":
            # Usar imagem existente
            if os.path.exists(slide["source"]):
                image_files.append(slide["source"])
                durations.append(slide["duration"])
            else:
                print(f"⚠️ Imagem não encontrada: {slide['source']}")
                # Criar slide de texto como fallback
                output_path = f"temp_images/slide_{i:03d}.png"
                create_text_image(
                    f"Slide {i+1}",
                    output_path
                )
                image_files.append(output_path)
                durations.append(slide["duration"])
    
    # Criar arquivo de lista para ffmpeg
    with open("temp_images/filelist.txt", "w", encoding="utf-8") as f:
        for i, (image_file, duration) in enumerate(zip(image_files, durations)):
            f.write(f"file '{image_file}'\n")
            f.write(f"duration {duration}\n")
        # Repetir última imagem para duração correta
        f.write(f"file '{image_files[-1]}'\n")
    
    # Comando ffmpeg
    ffmpeg_cmd = [
        "ffmpeg",
        "-f", "concat",
        "-safe", "0",
        "-i", "temp_images/filelist.txt",
        "-vsync", "vfr",
        "-pix_fmt", "yuv420p",
        "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2",
        "-r", "30",
        "-y",  # Sobrescrever arquivo existente
        "videos/DataFlow_Analytics_Apresentacao.mp4"
    ]
    
    print("🎬 Executando FFmpeg...")
    print(f"Comando: {' '.join(ffmpeg_cmd)}")
    
    try:
        # Executar ffmpeg
        result = subprocess.run(ffmpeg_cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Vídeo criado com sucesso!")
            print("📁 Local: videos/DataFlow_Analytics_Apresentacao.mp4")
            
            # Calcular duração total
            total_duration = sum(durations)
            print(f"⏱️ Duração total: {total_duration} segundos")
            print(f"📊 Resolução: 1920x1080")
            print(f"🎬 FPS: 30")
            
        else:
            print("❌ Erro ao criar vídeo:")
            print(result.stderr)
            
    except FileNotFoundError:
        print("❌ FFmpeg não encontrado!")
        print("📥 Para instalar FFmpeg no Windows:")
        print("1. Baixe de: https://ffmpeg.org/download.html")
        print("2. Extraia para C:\\ffmpeg")
        print("3. Adicione C:\\ffmpeg\\bin ao PATH")
        print("4. Reinicie o terminal")
        
        # Criar instruções alternativas
        create_alternative_instructions(image_files, durations)
        
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        create_alternative_instructions(image_files, durations)

def create_alternative_instructions(image_files, durations):
    """Criar instruções alternativas se ffmpeg não estiver disponível"""
    print("\n🔄 SOLUÇÃO ALTERNATIVA:")
    print("Se você não tem FFmpeg, pode usar estas opções:")
    
    # Criar arquivo de instruções
    instructions = """
# 🎬 INSTRUÇÕES PARA CRIAR VÍDEO MANUALMENTE

## Opção 1: Usando Windows Movie Maker ou similar
1. Abra o Windows Movie Maker ou outro editor de vídeo
2. Importe as imagens da pasta 'temp_images/'
3. Configure duração de cada slide conforme abaixo
4. Exporte como MP4 1920x1080

## Opção 2: Usando PowerPoint
1. Abra o PowerPoint
2. Crie slides com as imagens
3. Configure transições automáticas
4. Exporte como vídeo MP4

## Opção 3: Online (gratuito)
1. Acesse: https://www.animaker.com/ ou similar
2. Faça upload das imagens
3. Configure duração e transições
4. Exporte o vídeo

## Duração de cada slide:
"""
    
    for i, (image_file, duration) in enumerate(zip(image_files, durations)):
        instructions += f"Slide {i+1}: {duration} segundos\n"
    
    instructions += f"\nTotal: {sum(durations)} segundos"
    
    with open("INSTRUCOES_VIDEO.txt", "w", encoding="utf-8") as f:
        f.write(instructions)
    
    print("📝 Instruções salvas em: INSTRUCOES_VIDEO.txt")
    print("🖼️ Imagens prontas em: temp_images/")

def create_simple_slideshow():
    """Criar slideshow simples usando apenas imagens"""
    print("🎬 Criando slideshow simples...")
    
    # Lista de imagens principais
    main_images = [
        "gig_images/01-hero-section-gig.png",
        "gig_images/04-dashboard-section-gig.png", 
        "gig_images/06-pricing-section-gig.png",
        "gig_images/05-testimonials-section-gig.png",
        "gig_images/02-features-section-gig.png",
        "gig_images/03-benefits-section-gig.png"
    ]
    
    # Verificar quais imagens existem
    available_images = []
    for img in main_images:
        if os.path.exists(img):
            available_images.append(img)
        else:
            print(f"⚠️ Imagem não encontrada: {img}")
    
    if not available_images:
        print("❌ Nenhuma imagem encontrada!")
        return
    
    # Criar arquivo de lista simples
    with open("temp_images/simple_list.txt", "w", encoding="utf-8") as f:
        for img in available_images:
            f.write(f"file '{img}'\n")
            f.write("duration 5\n")
        f.write(f"file '{available_images[-1]}'\n")
    
    # Comando ffmpeg simples
    ffmpeg_cmd = [
        "ffmpeg",
        "-f", "concat", 
        "-safe", "0",
        "-i", "temp_images/simple_list.txt",
        "-vsync", "vfr",
        "-pix_fmt", "yuv420p",
        "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2",
        "-r", "30",
        "-y",
        "videos/DataFlow_Simple_Presentation.mp4"
    ]
    
    print("🎬 Executando FFmpeg para slideshow simples...")
    
    try:
        result = subprocess.run(ffmpeg_cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Slideshow simples criado!")
            print("📁 Local: videos/DataFlow_Simple_Presentation.mp4")
        else:
            print("❌ Erro ao criar slideshow:")
            print(result.stderr)
            
    except FileNotFoundError:
        print("❌ FFmpeg não encontrado. Use as instruções alternativas.")

if __name__ == "__main__":
    print("🎬 Iniciando criação de vídeo...")
    
    # Tentar criar vídeo completo primeiro
    create_video_with_ffmpeg()
    
    # Se falhar, criar slideshow simples
    print("\n🔄 Tentando slideshow simples...")
    create_simple_slideshow()
    
    print("\n✨ Processo concluído!")
    print("📁 Verifique a pasta 'videos/' para os arquivos gerados") 