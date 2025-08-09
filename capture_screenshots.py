import time
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager

def setup_driver():
    """Configurar o driver do Chrome"""
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Executar em background
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    return driver

def capture_section_screenshots():
    """Capturar screenshots de todas as seções"""
    driver = setup_driver()
    
    try:
        # Criar pasta para screenshots
        if not os.path.exists('screenshots'):
            os.makedirs('screenshots')
        
        # Navegar para a landing page
        driver.get("http://localhost:8000/LP.html")
        time.sleep(3)  # Aguardar carregamento
        
        # Lista de seções para capturar
        sections = [
            {"name": "01-hero-section", "index": 0, "description": "Seção Principal - Hero"},
            {"name": "02-features-section", "index": 1, "description": "Recursos Avançados"},
            {"name": "03-benefits-section", "index": 2, "description": "Benefícios e Resultados"},
            {"name": "04-dashboard-section", "index": 3, "description": "Dashboard em Tempo Real"},
            {"name": "05-testimonials-section", "index": 4, "description": "Depoimentos de Clientes"},
            {"name": "06-pricing-section", "index": 5, "description": "Planos e Preços"},
            {"name": "07-faq-section", "index": 6, "description": "Perguntas Frequentes"},
            {"name": "08-contact-section", "index": 7, "description": "Formulário de Contato"}
        ]
        
        print("🎯 Iniciando captura de screenshots...")
        
        for section in sections:
            print(f"📸 Capturando {section['description']}...")
            
            # Navegar para a seção
            driver.execute_script(f"showSection({section['index']})")
            time.sleep(2)  # Aguardar transição
            
            # Capturar screenshot
            filename = f"screenshots/{section['name']}.png"
            driver.save_screenshot(filename)
            print(f"✅ Salvo: {filename}")
            
            # Capturar versão mobile (se necessário)
            if section['index'] in [0, 1, 5]:  # Seções principais
                driver.set_window_size(375, 667)  # iPhone SE
                time.sleep(1)
                mobile_filename = f"screenshots/{section['name']}-mobile.png"
                driver.save_screenshot(mobile_filename)
                print(f"📱 Salvo mobile: {mobile_filename}")
                driver.set_window_size(1920, 1080)  # Voltar ao desktop
        
        # Capturar menu aberto
        print("🍔 Capturando menu de navegação...")
        driver.set_window_size(1920, 1080)
        driver.get("http://localhost:8000/LP.html")
        time.sleep(2)
        
        # Abrir menu
        menu_toggle = driver.find_element(By.ID, "menuToggle")
        menu_toggle.click()
        time.sleep(1)
        
        menu_filename = "screenshots/09-navigation-menu.png"
        driver.save_screenshot(menu_filename)
        print(f"✅ Salvo: {menu_filename}")
        
        # Capturar popup de lead magnet
        print("🎁 Capturando popup de lead magnet...")
        driver.get("http://localhost:8000/LP.html")
        time.sleep(2)
        
        # Simular popup (executar JavaScript para mostrar)
        driver.execute_script("""
            document.getElementById('leadMagnetPopup').style.display = 'flex';
        """)
        time.sleep(1)
        
        popup_filename = "screenshots/10-lead-magnet-popup.png"
        driver.save_screenshot(popup_filename)
        print(f"✅ Salvo: {popup_filename}")
        
        print("\n🎉 Todas as capturas concluídas com sucesso!")
        print("📁 Screenshots salvos na pasta 'screenshots/'")
        
    except Exception as e:
        print(f"❌ Erro durante a captura: {e}")
    
    finally:
        driver.quit()

def capture_responsive_screenshots():
    """Capturar screenshots responsivos"""
    driver = setup_driver()
    
    try:
        driver.get("http://localhost:8000/LP.html")
        time.sleep(3)
        
        # Diferentes tamanhos de tela
        screen_sizes = [
            {"name": "desktop", "width": 1920, "height": 1080},
            {"name": "laptop", "width": 1366, "height": 768},
            {"name": "tablet", "width": 768, "height": 1024},
            {"name": "mobile", "width": 375, "height": 667},
            {"name": "mobile-large", "width": 414, "height": 896}
        ]
        
        print("📱 Capturando screenshots responsivos...")
        
        for size in screen_sizes:
            driver.set_window_size(size["width"], size["height"])
            time.sleep(2)
            
            filename = f"screenshots/responsive-{size['name']}.png"
            driver.save_screenshot(filename)
            print(f"✅ {size['name']}: {filename}")
    
    except Exception as e:
        print(f"❌ Erro: {e}")
    
    finally:
        driver.quit()

if __name__ == "__main__":
    print("🚀 Iniciando captura de screenshots para o GIG...")
    
    # Capturar seções principais
    capture_section_screenshots()
    
    # Capturar responsividade
    capture_responsive_screenshots()
    
    print("\n✨ Processo concluído! Agora você tem todas as imagens para seu GIG.")
    print("\n📋 Checklist de imagens criadas:")
    print("✅ 8 screenshots das seções principais")
    print("✅ 3 screenshots mobile das seções principais")
    print("✅ 1 screenshot do menu de navegação")
    print("✅ 1 screenshot do popup de lead magnet")
    print("✅ 5 screenshots responsivos")
    print("\n🎯 Total: 18 imagens profissionais para seu GIG!") 