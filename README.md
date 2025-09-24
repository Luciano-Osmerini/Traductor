# 🌍 Traductor Avanzado - Texto y Páginas Web

Un traductor web que puede traducir tanto texto individual como páginas web completas del inglés al español.

## 🚀 Características

- **Traducción de texto**: Traduce texto directamente
- **Traducción de páginas web**: Extrae y traduce todo el contenido de cualquier URL
- **Interfaz moderna**: Diseño responsivo con pestañas
- **Procesamiento inteligente**: Elimina elementos innecesarios de las páginas web
- **Manejo de textos largos**: Divide automáticamente textos grandes para mejor traducción

## 🌐 **OPCIÓN FÁCIL: Usar en línea (SIN INSTALAR NADA)**

### Para usuarios que solo quieren usar la aplicación:

**¡Tu amigo solo necesita abrir un enlace en su navegador!**

1. **Render.com** (Gratis, recomendado):
   - Ve a [render.com](https://render.com)
   - Conecta tu GitHub
   - Despliega este repositorio
   - Comparte el enlace generado

2. **Railway.app** (Gratis):
   - Ve a [railway.app](https://railway.app)
   - Conecta GitHub y despliega

3. **Vercel** (Gratis):
   - Ve a [vercel.com](https://vercel.com)
   - Importa desde GitHub

**📱 Tu amigo solo necesita:**
- Un navegador web
- El enlace que tú le compartas
- ¡Eso es todo! 🎉

---

## 🛠️ **Para desarrolladores: Instalación local**

### Requisitos
- Python 3.7 o superior
- Conexión a internet

### Instalación rápida

```bash
# 1. Clona el repositorio
git clone [URL-DE-TU-REPOSITORIO]
cd Traductor

# 2. Instala dependencias
pip install -r requirements.txt

# 3. Ejecuta
python Traductor.py
```

### Instalación con entorno virtual (recomendado)

```bash
# 1. Clona el repositorio
git clone [URL-DE-TU-REPOSITORIO]
cd Traductor

# 2. Crea entorno virtual
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate

# 3. Instala dependencias
pip install -r requirements.txt

# 4. Ejecuta
python Traductor.py
```

Luego abre: `http://127.0.0.1:5000`

---

## 🌐 Ejemplos de URLs para probar

- `https://www.bbc.com/news` - Noticias de BBC
- `https://en.wikipedia.org/wiki/Python_(programming_language)` - Wikipedia
- `https://techcrunch.com` - TechCrunch
- `https://stackoverflow.com/questions/tagged/python` - Stack Overflow

## 📁 Estructura del proyecto

```
Traductor/
│
├── Traductor.py           # Aplicación principal Flask
├── requirements.txt       # Dependencias de Python
├── Procfile              # Para despliegue en la nube
├── runtime.txt           # Versión de Python para la nube
├── README.md             # Este archivo
│
└── templates/
    └── index.html        # Interfaz web
```

## 🚀 **Despliegue en la nube (para creadores)**

### Render.com (Recomendado - Gratis forever)
1. Sube tu código a GitHub
2. Ve a [render.com](https://render.com) y crea cuenta
3. Conecta tu repositorio de GitHub
4. Clic en "New Web Service"
5. Selecciona tu repositorio
6. Render detectará automáticamente que es Python
7. ¡Deploy automático! Te da una URL pública

### Railway.app
1. Ve a [railway.app](https://railway.app)
2. "Start a New Project" → "Deploy from GitHub repo"
3. Selecciona tu repositorio
4. Deploy automático

### Vercel
1. Ve a [vercel.com](https://vercel.com)
2. "Import Project" desde GitHub
3. Deploy automático

## 🔧 Funcionalidades técnicas

- **Extracción web**: Usa Beautiful Soup para extraer contenido limpio
- **Traducción**: Utiliza Google Translator via deep-translator
- **Manejo de errores**: Validación de URLs y manejo de excepciones
- **Optimización**: División de textos largos para mejor rendimiento

## 🐛 Solución de problemas

### Error de módulos no encontrados
```bash
pip install -r requirements.txt
```

### Error de conexión
- Verifica tu conexión a internet
- Algunas páginas pueden bloquear bots (es normal)

### La página no se traduce
- Verifica que la URL sea válida
- Algunos sitios pueden tener protección anti-scraping

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -am 'Agrega nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto está bajo la Licencia MIT.

## ⚠️ Nota importante

Este traductor es para uso educativo y personal. Respeta los términos de servicio de las páginas web que traduzcas.