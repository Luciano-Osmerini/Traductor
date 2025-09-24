from flask import Flask, render_template, request, jsonify
from deep_translator import GoogleTranslator
import requests
from bs4 import BeautifulSoup
import re
from urllib.parse import urljoin, urlparse

app = Flask(__name__)

def es_url_valida(url):
    """Verifica si la URL es válida"""
    try:
        resultado = urlparse(url)
        return all([resultado.scheme, resultado.netloc])
    except:
        return False

def extraer_contenido_web(url):
    """Extrae el contenido de texto de una página web"""
    try:
        # Agregar protocolo si no existe
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Remover elementos innecesarios
        for elemento in soup(["script", "style", "nav", "footer", "header", "aside", "noscript"]):
            elemento.decompose()
        
        # Extraer texto de elementos principales
        contenido = []
        
        # Título de la página
        titulo = soup.find('title')
        if titulo:
            contenido.append(f"Título: {titulo.get_text().strip()}")
        
        # Texto principal
        elementos_texto = soup.find_all(['p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li', 'div'])
        
        for elemento in elementos_texto:
            texto = elemento.get_text().strip()
            if texto and len(texto) > 10:  # Filtrar textos muy cortos
                contenido.append(texto)
        
        return '\n\n'.join(contenido)
    
    except requests.exceptions.RequestException as e:
        return f"Error al acceder a la URL: {str(e)}"
    except Exception as e:
        return f"Error al procesar la página: {str(e)}"

def traducir_texto_largo(texto, origen="auto", destino="es"):
    """Traduce texto largo dividiéndolo en fragmentos"""
    if not texto:
        return ""
    
    # Dividir el texto en fragmentos de aproximadamente 4000 caracteres
    fragmentos = []
    palabras = texto.split()
    fragmento_actual = ""
    
    for palabra in palabras:
        if len(fragmento_actual + " " + palabra) < 4000:
            fragmento_actual += " " + palabra if fragmento_actual else palabra
        else:
            if fragmento_actual:
                fragmentos.append(fragmento_actual)
            fragmento_actual = palabra
    
    if fragmento_actual:
        fragmentos.append(fragmento_actual)
    
    # Traducir cada fragmento
    traduccion_completa = []
    
    for fragmento in fragmentos:
        try:
            traduccion = GoogleTranslator(source=origen, target=destino).translate(fragmento)
            traduccion_completa.append(traduccion)
        except Exception as e:
            traduccion_completa.append(f"[Error en traducción: {str(e)}]")
    
    return "\n\n".join(traduccion_completa)

@app.route("/", methods=["GET", "POST"])
def index():
    traduccion = ""
    contenido_original = ""
    url_procesada = ""
    
    if request.method == "POST":
        # Verificar si es traducción de texto o URL
        if "texto" in request.form and request.form["texto"]:
            # Traducción de texto normal
            texto = request.form["texto"]
            traduccion = GoogleTranslator(source="en", target="es").translate(texto)
        
        elif "url" in request.form and request.form["url"]:
            # Traducción de página web
            url = request.form["url"].strip()
            
            if es_url_valida(url) or '.' in url:  # Validación básica
                url_procesada = url
                contenido_original = extraer_contenido_web(url)
                
                if not contenido_original.startswith("Error"):
                    traduccion = traducir_texto_largo(contenido_original)
                else:
                    traduccion = contenido_original
            else:
                traduccion = "URL no válida. Por favor, ingresa una URL correcta."
    
    return render_template("index.html", 
                         traduccion=traduccion, 
                         contenido_original=contenido_original,
                         url_procesada=url_procesada)

if __name__ == "__main__":
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
