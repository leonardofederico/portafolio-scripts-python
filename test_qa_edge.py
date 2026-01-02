from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print("--- INICIANDO TEST DE QA (EN EDGE) ---")
print("Abriendo navegador Edge...")

# CAMBIO IMPORTANTE: Aquí llamamos a Edge en lugar de Chrome
driver = webdriver.Edge()

try:
    # 1. Navegar a la web de pruebas
    driver.get("https://www.saucedemo.com/")
    print("Web cargada.")
    time.sleep(2) # Pausa para ver

    # 2. Encontrar elementos
    usuario = driver.find_element(By.ID, "user-name")
    clave = driver.find_element(By.ID, "password")
    boton = driver.find_element(By.ID, "login-button")

    # 3. Acciones
    usuario.send_keys("standard_user")
    clave.send_keys("secret_sauce")
    print("Credenciales escritas.")
    time.sleep(1)
    
    boton.click()
    print("Click en Login realizado.")

    # 4. Validar
    time.sleep(2)
    if "inventory" in driver.current_url:
        # --- LÍNEAS NUEVAS ---
        nombre_foto = "evidencia_login_ok.png"
        driver.save_screenshot(nombre_foto)     ### <--- ¡LA MAGIA!
        print(f"📸 FOTO GUARDADA: Revisa el archivo '{nombre_foto}'") ### <--- AVISO
        # ---------------------
        
        print("✅ TEST PASSED: Login exitoso!")
    else:
        print("❌ TEST FAILED: Algo salió mal.")

except Exception as e:
    print(f"Error: {e}")

input("\nPresiona ENTER en esta terminal para cerrar el navegador...")
driver.quit()