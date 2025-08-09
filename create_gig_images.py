from PIL import Image, ImageDraw, ImageFont
import os
import textwrap

def create_annotated_image(input_path, output_path, title, description, features=None):
    """Criar imagem com anotações para o GIG"""
    try:
        # Abrir imagem original
        img = Image.open(input_path)
        
        # Criar nova imagem com espaço para anotações
        width, height = img.size
        new_height = height + 200  # Espaço para título e descrição
        new_img = Image.new('RGB', (width, new_height), (10, 10, 10))
        
        # Colar imagem original
        new_img.paste(img, (0, 0))
        
        # Criar objeto para desenhar
        draw = ImageDraw.Draw(new_img)
        
        # Tentar carregar fonte (usar padrão se não disponível)
        try:
            font_large = ImageFont.truetype("arial.ttf", 32)
            font_medium = ImageFont.truetype("arial.ttf", 18)
            font_small = ImageFont.truetype("arial.ttf", 14)
        except:
            font_large = ImageFont.load_default()
            font_medium = ImageFont.load_default()
            font_small = ImageFont.load_default()
        
        # Desenhar título
        title_color = (255, 215, 0)  # Dourado
        draw.text((20, height + 20), title, fill=title_color, font=font_large)
        
        # Desenhar descrição
        desc_color = (255, 255, 255)  # Branco
        draw.text((20, height + 70), description, fill=desc_color, font=font_medium)
        
        # Desenhar features se fornecidas
        if features:
            y_offset = height + 120
            for feature in features:
                draw.text((20, y_offset), f"✓ {feature}", fill=(0, 212, 255), font=font_small)
                y_offset += 25
        
        # Salvar imagem
        new_img.save(output_path, quality=95)
        print(f"✅ Criado: {output_path}")
        
    except Exception as e:
        print(f"❌ Erro ao processar {input_path}: {e}")

def create_gig_images():
    """Criar todas as imagens para o GIG"""
    
    # Criar pasta para imagens do GIG
    if not os.path.exists('gig_images'):
        os.makedirs('gig_images')
    
    # Configurações das imagens
    images_config = [
        {
            "input": "screenshots/01-hero-section.png",
            "output": "gig_images/01-hero-section-gig.png",
            "title": "🎯 SEÇÃO PRINCIPAL - HERO",
            "description": "Design moderno com efeito holográfico e CTAs estratégicos",
            "features": [
                "Título animado com gradiente dourado",
                "Botões de call-to-action otimizados",
                "Efeito holográfico interativo",
                "Design responsivo e acessível"
            ]
        },
        {
            "input": "screenshots/02-features-section.png",
            "output": "gig_images/02-features-section-gig.png",
            "title": "🚀 RECURSOS AVANÇADOS",
            "description": "Apresentação dos principais recursos da plataforma",
            "features": [
                "Cards interativos com hover effects",
                "Ícones profissionais e animados",
                "Layout em grid responsivo",
                "Transições suaves entre seções"
            ]
        },
        {
            "input": "screenshots/03-benefits-section.png",
            "output": "gig_images/03-benefits-section-gig.png",
            "title": "📊 BENEFÍCIOS E RESULTADOS",
            "description": "Métricas reais e resultados comprovados",
            "features": [
                "Números impactantes com animações",
                "Ícones temáticos para cada benefício",
                "Layout limpo e focado em conversão",
                "Credibilidade através de estatísticas"
            ]
        },
        {
            "input": "screenshots/04-dashboard-section.png",
            "output": "gig_images/04-dashboard-section-gig.png",
            "title": "📈 DASHBOARD EM TEMPO REAL",
            "description": "Visualização de dados e métricas em tempo real",
            "features": [
                "Imagem de dashboard profissional",
                "Foco na funcionalidade principal",
                "Design clean e moderno",
                "Demonstração visual do produto"
            ]
        },
        {
            "input": "screenshots/05-testimonials-section.png",
            "output": "gig_images/05-testimonials-section-gig.png",
            "title": "💬 DEPOIMENTOS DE CLIENTES",
            "description": "Social proof com casos de sucesso reais",
            "features": [
                "Cards de depoimentos elegantes",
                "Logos das empresas clientes",
                "Testemunhos autênticos e impactantes",
                "Layout que inspira confiança"
            ]
        },
        {
            "input": "screenshots/06-pricing-section.png",
            "output": "gig_images/06-pricing-section-gig.png",
            "title": "💰 PLANOS E PREÇOS",
            "description": "Estrutura de preços clara e atrativa",
            "features": [
                "3 planos bem diferenciados",
                "Destaque para o plano mais popular",
                "CTAs específicos para cada plano",
                "Badges de garantia e segurança"
            ]
        },
        {
            "input": "screenshots/07-faq-section.png",
            "output": "gig_images/07-faq-section-gig.png",
            "title": "❓ PERGUNTAS FREQUENTES",
            "description": "FAQ interativo com trust badges",
            "features": [
                "Accordion interativo",
                "Trust badges de segurança",
                "Perguntas estratégicas respondidas",
                "Redução de objeções de vendas"
            ]
        },
        {
            "input": "screenshots/08-contact-section.png",
            "output": "gig_images/08-contact-section-gig.png",
            "title": "📧 FORMULÁRIO DE CONTATO",
            "description": "Formulário qualificado e otimizado para conversão",
            "features": [
                "Validação em tempo real",
                "Campos estratégicos para qualificação",
                "Design profissional e confiável",
                "Integração com analytics"
            ]
        },
        {
            "input": "screenshots/09-navigation-menu.png",
            "output": "gig_images/09-navigation-menu-gig.png",
            "title": "🍔 MENU DE NAVEGAÇÃO",
            "description": "Menu hamburger elegante com navegação completa",
            "features": [
                "Menu flutuante com overlay",
                "Navegação direta entre seções",
                "Design moderno e intuitivo",
                "Acessibilidade completa"
            ]
        },
        {
            "input": "screenshots/10-lead-magnet-popup.png",
            "output": "gig_images/10-lead-magnet-gig.png",
            "title": "🎁 POPUP DE LEAD MAGNET",
            "description": "Captura de leads com oferta de valor",
            "features": [
                "Popup não intrusivo",
                "Oferta de valor clara",
                "Formulário simples e eficaz",
                "Design que converte"
            ]
        },
        {
            "input": "screenshots/responsive-mobile.png",
            "output": "gig_images/11-responsive-mobile-gig.png",
            "title": "📱 DESIGN RESPONSIVO",
            "description": "Perfeito em todos os dispositivos",
            "features": [
                "Otimizado para mobile",
                "Navegação touch-friendly",
                "Carregamento rápido",
                "Experiência consistente"
            ]
        }
    ]
    
    print("🎨 Criando imagens otimizadas para o GIG...")
    
    for config in images_config:
        if os.path.exists(config["input"]):
            create_annotated_image(
                config["input"],
                config["output"],
                config["title"],
                config["description"],
                config.get("features")
            )
        else:
            print(f"⚠️ Arquivo não encontrado: {config['input']}")
    
    print("\n✨ Todas as imagens do GIG foram criadas!")
    print("📁 Imagens salvas na pasta 'gig_images/'")
    print("\n🎯 Próximos passos:")
    print("1. Use as imagens da pasta 'gig_images/' no seu GIG")
    print("2. As imagens têm anotações profissionais")
    print("3. São otimizadas para conversão no Fiverr")

if __name__ == "__main__":
    create_gig_images() 