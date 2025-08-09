try:
    from moviepy.editor import *
    from moviepy.video.tools.segmenting import findObjects
except ImportError:
    print("❌ MoviePy não encontrado. Instalando...")
    import subprocess
    subprocess.check_call(["pip", "install", "moviepy"])
    from moviepy.editor import *
    from moviepy.video.tools.segmenting import findObjects

import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import textwrap

def create_text_clip(text, duration=3, fontsize=70, color='white', bg_color='black'):
    """Criar clip de texto animado"""
    txt_clip = TextClip(text, fontsize=fontsize, color=color, font='Arial-Bold')
    txt_clip = txt_clip.set_duration(duration).set_position('center')
    
    # Criar background
    bg_clip = ColorClip(size=(1920, 1080), color=bg_color)
    bg_clip = bg_clip.set_duration(duration)
    
    # Combinar texto e background
    final_clip = CompositeVideoClip([bg_clip, txt_clip])
    return final_clip

def create_image_clip(image_path, duration=4, zoom_effect=True):
    """Criar clip de imagem com efeitos"""
    try:
        # Carregar imagem
        img_clip = ImageClip(image_path)
        
        # Redimensionar para 1920x1080 mantendo proporção
        img_clip = img_clip.resize(height=1080)
        
        # Centralizar
        img_clip = img_clip.set_position('center')
        
        # Adicionar efeito de zoom suave
        if zoom_effect:
            img_clip = img_clip.resize(lambda t: 1 + 0.1 * t / duration)
        
        # Definir duração
        img_clip = img_clip.set_duration(duration)
        
        return img_clip
    except Exception as e:
        print(f"Erro ao processar imagem {image_path}: {e}")
        # Retornar clip de texto como fallback
        return create_text_clip(f"Imagem: {os.path.basename(image_path)}", duration)

def create_transition_clip(duration=1):
    """Criar clip de transição"""
    # Criar gradiente de transição
    def make_frame(t):
        progress = t / duration
        frame = np.zeros((1080, 1920, 3), dtype=np.uint8)
        
        # Gradiente dourado
        for i in range(1920):
            intensity = int(255 * (1 - abs(i - 1920/2) / (1920/2)) * progress)
            frame[:, i] = [intensity, int(intensity * 0.84), 0]
        
        return frame
    
    return VideoClip(make_frame, duration=duration)

def create_video_presentation():
    """Criar vídeo de apresentação da landing page"""
    
    # Criar pasta para vídeos
    if not os.path.exists('videos'):
        os.makedirs('videos')
    
    print("🎬 Iniciando criação do vídeo de apresentação...")
    
    # Lista de clips
    clips = []
    
    # 1. Título principal
    print("📝 Criando título principal...")
    title_clip = create_text_clip(
        "DataFlow Analytics\nLanding Page Profissional",
        duration=4,
        fontsize=80,
        color='#FFD700',
        bg_color='#0a0a0a'
    )
    clips.append(title_clip)
    
    # 2. Transição
    clips.append(create_transition_clip(1))
    
    # 3. Visão geral
    print("📋 Criando visão geral...")
    overview_clip = create_text_clip(
        "Análise de Dados em Tempo Real\ncom IA Preditiva",
        duration=3,
        fontsize=70,
        color='#00d4ff',
        bg_color='#0a0a0a'
    )
    clips.append(overview_clip)
    
    # 4. Transição
    clips.append(create_transition_clip(1))
    
    # 5. Seção Hero
    print("🎯 Processando seção Hero...")
    if os.path.exists('gig_images/01-hero-section-gig.png'):
        hero_clip = create_image_clip('gig_images/01-hero-section-gig.png', 5)
        clips.append(hero_clip)
    
    # 6. Transição
    clips.append(create_transition_clip(1))
    
    # 7. Recursos
    print("🚀 Processando recursos...")
    if os.path.exists('gig_images/02-features-section-gig.png'):
        features_clip = create_image_clip('gig_images/02-features-section-gig.png', 5)
        clips.append(features_clip)
    
    # 8. Transição
    clips.append(create_transition_clip(1))
    
    # 9. Benefícios
    print("📊 Processando benefícios...")
    if os.path.exists('gig_images/03-benefits-section-gig.png'):
        benefits_clip = create_image_clip('gig_images/03-benefits-section-gig.png', 5)
        clips.append(benefits_clip)
    
    # 10. Transição
    clips.append(create_transition_clip(1))
    
    # 11. Dashboard
    print("📈 Processando dashboard...")
    if os.path.exists('gig_images/04-dashboard-section-gig.png'):
        dashboard_clip = create_image_clip('gig_images/04-dashboard-section-gig.png', 5)
        clips.append(dashboard_clip)
    
    # 12. Transição
    clips.append(create_transition_clip(1))
    
    # 13. Depoimentos
    print("💬 Processando depoimentos...")
    if os.path.exists('gig_images/05-testimonials-section-gig.png'):
        testimonials_clip = create_image_clip('gig_images/05-testimonials-section-gig.png', 5)
        clips.append(testimonials_clip)
    
    # 14. Transição
    clips.append(create_transition_clip(1))
    
    # 15. Preços
    print("💰 Processando preços...")
    if os.path.exists('gig_images/06-pricing-section-gig.png'):
        pricing_clip = create_image_clip('gig_images/06-pricing-section-gig.png', 5)
        clips.append(pricing_clip)
    
    # 16. Transição
    clips.append(create_transition_clip(1))
    
    # 17. FAQ
    print("❓ Processando FAQ...")
    if os.path.exists('gig_images/07-faq-section-gig.png'):
        faq_clip = create_image_clip('gig_images/07-faq-section-gig.png', 5)
        clips.append(faq_clip)
    
    # 18. Transição
    clips.append(create_transition_clip(1))
    
    # 19. Contato
    print("📧 Processando contato...")
    if os.path.exists('gig_images/08-contact-section-gig.png'):
        contact_clip = create_image_clip('gig_images/08-contact-section-gig.png', 5)
        clips.append(contact_clip)
    
    # 20. Transição
    clips.append(create_transition_clip(1))
    
    # 21. Menu de navegação
    print("🍔 Processando menu...")
    if os.path.exists('gig_images/09-navigation-menu-gig.png'):
        menu_clip = create_image_clip('gig_images/09-navigation-menu-gig.png', 4)
        clips.append(menu_clip)
    
    # 22. Transição
    clips.append(create_transition_clip(1))
    
    # 23. Lead Magnet
    print("🎁 Processando lead magnet...")
    if os.path.exists('gig_images/10-lead-magnet-gig.png'):
        lead_clip = create_image_clip('gig_images/10-lead-magnet-gig.png', 4)
        clips.append(lead_clip)
    
    # 24. Transição
    clips.append(create_transition_clip(1))
    
    # 25. Responsivo
    print("📱 Processando responsivo...")
    if os.path.exists('gig_images/11-responsive-mobile-gig.png'):
        responsive_clip = create_image_clip('gig_images/11-responsive-mobile-gig.png', 4)
        clips.append(responsive_clip)
    
    # 26. Transição
    clips.append(create_transition_clip(1))
    
    # 27. Métricas e resultados
    print("📈 Criando métricas...")
    metrics_clip = create_text_clip(
        "Resultados Esperados:\n\n+40% mais cliques\n+60% mais conversões\n+80% mais confiança\n+100% mais profissionalismo",
        duration=6,
        fontsize=60,
        color='#10b981',
        bg_color='#0a0a0a'
    )
    clips.append(metrics_clip)
    
    # 28. Transição
    clips.append(create_transition_clip(1))
    
    # 29. Valor de mercado
    print("💰 Criando valor de mercado...")
    value_clip = create_text_clip(
        "Valor de Mercado:\n\nPacote Básico: R$ 8.000 - R$ 12.000\nPacote Profissional: R$ 15.000 - R$ 20.000\nPacote Enterprise: R$ 20.000 - R$ 25.000",
        duration=8,
        fontsize=55,
        color='#FFD700',
        bg_color='#0a0a0a'
    )
    clips.append(value_clip)
    
    # 30. Transição
    clips.append(create_transition_clip(1))
    
    # 31. Call to action final
    print("🎯 Criando call to action...")
    cta_clip = create_text_clip(
        "Pronto para Dominar o Fiverr?\n\nUse esta landing page profissional\ne transforme seus dados em resultados!",
        duration=5,
        fontsize=70,
        color='#FFD700',
        bg_color='#0a0a0a'
    )
    clips.append(cta_clip)
    
    # Concatenar todos os clips
    print("🎬 Concatenando clips...")
    final_video = concatenate_videoclips(clips, method="compose")
    
    # Adicionar música de fundo (opcional)
    # Se você tiver um arquivo de música, descomente as linhas abaixo:
    # try:
    #     background_music = AudioFileClip("background_music.mp3")
    #     background_music = background_music.set_duration(final_video.duration)
    #     background_music = background_music.volumex(0.3)
    #     final_video = final_video.set_audio(background_music)
    # except:
    #     print("Música de fundo não encontrada, continuando sem áudio")
    
    # Salvar vídeo
    print("💾 Salvando vídeo...")
    output_path = "videos/DataFlow_Analytics_Apresentacao.mp4"
    final_video.write_videofile(
        output_path,
        fps=30,
        codec='libx264',
        audio_codec='aac',
        temp_audiofile='temp-audio.m4a',
        remove_temp=True
    )
    
    print(f"✅ Vídeo criado com sucesso: {output_path}")
    print(f"📊 Duração total: {final_video.duration:.1f} segundos")
    print(f"🎬 Resolução: 1920x1080")
    
    # Limpar memória
    final_video.close()
    for clip in clips:
        clip.close()

if __name__ == "__main__":
    create_video_presentation() 