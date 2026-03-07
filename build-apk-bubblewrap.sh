# 📱 Guía Completa: Convertir VRPIFA PWA a APK Android

## 🎯 3 Métodos para Crear tu APK

---

## ⚡ MÉTODO 1: PWABuilder (MÁS FÁCIL - RECOMENDADO)

### ✅ Ventajas
- No requiere instalación de software
- Proceso completamente online
- APK listo en minutos
- Compatible con Google Play Store

### 📋 Requisitos Previos
1. Tu PWA debe estar desplegada en internet con **HTTPS**
2. URL pública accesible (ej: `https://mi-vrpifa.herokuapp.com`)

### 🚀 Pasos Detallados

#### Paso 1: Desplegar tu PWA en Internet

**Opción A - Heroku (Gratis, recomendado)**
```bash
# 1. Instalar Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli
# 2. Desde la carpeta tournament_pwa:

heroku login
heroku create mi-vrpifa-app
git init
git add .
git commit -m "Deploy PWA"
git push heroku main

# Tu app estará en: https://mi-vrpifa-app.herokuapp.com
```

**Opción B - Railway.app (Gratis, más rápido)**
1. Ve a https://railway.app
2. Conecta con GitHub
3. Importa el repositorio
4. Railway detecta Flask automáticamente
5. ¡Desplegado! URL: `https://tu-app.railway.app`

**Opción C - Render.com (Gratis)**
1. Ve a https://render.com
2. "New Web Service"
3. Conecta repositorio
4. Build Command: `pip install -r requirements.txt`
5. Start Command: `gunicorn app:app`
6. ¡Desplegado!

#### Paso 2: Generar APK con PWABuilder

1. **Ve a:** https://www.pwabuilder.com/

2. **Ingresa tu URL:**
   - Pega la URL de tu PWA (ej: `https://mi-vrpifa-app.herokuapp.com`)
   - Click en "Start"

3. **Revisar Puntuación:**
   - PWABuilder analizará tu app
   - Asegúrate de tener al menos 80+ puntos
   - Si hay errores, corrígelos primero

4. **Generar APK:**
   - Click en "Package for Stores"
   - Selecciona **"Android"**
   - Click en "Generate Package"

5. **Configurar Opciones:**
   ```
   Package ID: com.vrpifa.tournament
   App name: VRPIFA Tournament Manager
   Launcher name: VRPIFA
   Version: 1.0.0
   Version code: 1
   Host: tu-url-de-pwa.com
   Start URL: /
   ```

6. **Descargar:**
   - Click en "Download"
   - Recibirás un archivo `.apk` o `.aab`

#### Paso 3: Firmar APK (Para Publicar)

```bash
# Generar keystore (solo una vez)
keytool -genkey -v -keystore vrpifa-release.keystore \
  -alias vrpifa -keyalg RSA -keysize 2048 -validity 10000

# Firmar APK
jarsigner -verbose -sigalg SHA256withRSA -digestalg SHA-256 \
  -keystore vrpifa-release.keystore app-release-unsigned.apk vrpifa

# Alinear APK
zipalign -v 4 app-release-unsigned.apk VRPIFA-signed.apk
```

#### Paso 4: Instalar en Android

**Para Testing:**
1. Activa "Fuentes desconocidas" en tu Android
2. Copia el APK a tu teléfono
3. Abre el archivo y permite la instalación
4. ¡Listo!

**Para Google Play Store:**
1. Crea una cuenta de desarrollador ($25 USD única vez)
2. Sube el APK firmado en Google Play Console
3. Llena la información de la app
4. Envía a revisión

---

## 🔧 MÉTODO 2: Bubblewrap / TWA (INTERMEDIO)

### ✅ Ventajas
- Control total sobre el proceso
- Genera APK optimizado (Trusted Web Activity)
- Ideal para Google Play Store
- APK más pequeño y rápido

### 📋 Requisitos
- Node.js 14+ instalado
- JDK 11+ (OpenJDK recomendado)
- Android SDK Platform Tools

### 🚀 Instalación de Dependencias

#### Windows
```bash
# 1. Instalar Node.js
# Descarga de: https://nodejs.org/

# 2. Instalar JDK
# Descarga de: https://adoptium.net/

# 3. Instalar Android SDK
# Descarga Android Studio: https://developer.android.com/studio
# O solo SDK: https://developer.android.com/studio#command-tools

# 4. Configurar variables de entorno
setx JAVA_HOME "C:\Program Files\Eclipse Adoptium\jdk-11.0.x"
setx ANDROID_HOME "C:\Users\TuUsuario\AppData\Local\Android\Sdk"
setx PATH "%PATH%;%ANDROID_HOME%\platform-tools;%ANDROID_HOME%\build-tools\33.0.0"
```

#### Mac/Linux
```bash
# 1. Instalar Node.js
brew install node  # Mac
# o
sudo apt install nodejs npm  # Ubuntu/Debian

# 2. Instalar JDK
brew install openjdk@11  # Mac
# o
sudo apt install openjdk-11-jdk  # Ubuntu

# 3. Instalar Android SDK
brew install --cask android-studio  # Mac
# o descarga de: https://developer.android.com/studio

# 4. Variables de entorno (agregar a ~/.bashrc o ~/.zshrc)
export ANDROID_HOME=$HOME/Android/Sdk
export PATH=$PATH:$ANDROID_HOME/platform-tools:$ANDROID_HOME/build-tools/33.0.0
```

### 🎯 Crear APK con Bubblewrap

```bash
# 1. Instalar Bubblewrap CLI
npm install -g @bubblewrap/cli

# 2. Inicializar proyecto TWA
cd tournament_pwa
bubblewrap init --manifest https://tu-dominio.com/manifest.json

# El CLI te pedirá:
# - Domain: tu-dominio.com
# - Name: VRPIFA Tournament Manager
# - Package ID: com.vrpifa.tournament
# - Start URL: /
# - Icon URL: https://tu-dominio.com/static/icons/icon-512.png
# - Theme Color: #0a3d2c
# - Background Color: #0a3d2c

# 3. Construir APK
bubblewrap build

# 4. El APK estará en: ./app-release-signed.apk
```

### 🔑 Firma Digital Automática

Bubblewrap genera automáticamente una keystore en:
```
~/.bubblewrap/keystore
```

Para usar tu propia keystore:
```bash
bubblewrap build --skipSigning
jarsigner -verbose -sigalg SHA256withRSA \
  -digestalg SHA-256 \
  -keystore tu-keystore.keystore \
  app-release-unsigned.apk tu-alias
```

### 🚀 Actualizar APK

```bash
# Cambiar versión
bubblewrap update --versionCode=2 --versionName="1.0.1"

# Reconstruir
bubblewrap build
```

---

## 🛠️ MÉTODO 3: Capacitor (MÁXIMO CONTROL)

### ✅ Ventajas
- Control total sobre funcionalidades nativas
- Acceso a APIs de Android
- Personalización completa
- Mejor para apps complejas

### 📋 Requisitos
- Node.js 14+
- Android Studio instalado
- Conocimientos básicos de Android

### 🚀 Pasos Completos

#### 1. Instalar Capacitor
```bash
cd tournament_pwa

# Instalar Capacitor
npm init -y
npm install @capacitor/core @capacitor/cli
npm install @capacitor/android
```

#### 2. Inicializar Proyecto
```bash
npx cap init

# Te pedirá:
# App name: VRPIFA Tournament Manager
# App ID: com.vrpifa.tournament
# Web directory: templates
```

#### 3. Configurar capacitor.config.json
```json
{
  "appId": "com.vrpifa.tournament",
  "appName": "VRPIFA",
  "webDir": "templates",
  "server": {
    "url": "http://localhost:5000",
    "cleartext": true
  },
  "android": {
    "backgroundColor": "#0a3d2c",
    "allowMixedContent": true
  }
}
```

#### 4. Agregar Plataforma Android
```bash
npx cap add android
```

#### 5. Copiar Archivos Web
```bash
npx cap copy android
```

#### 6. Abrir en Android Studio
```bash
npx cap open android
```

#### 7. Construir APK desde Android Studio
1. Build → Generate Signed Bundle / APK
2. APK → Next
3. Create new keystore (si no tienes una)
4. Llena información de firma
5. Release → Finish
6. APK en: `android/app/release/app-release.apk`

### 🔧 Script Automatizado para Capacitor

Guarda como `build-apk.sh`:
```bash
#!/bin/bash
echo "🏗️ Building VRPIFA APK with Capacitor..."

# Sync web assets
npx cap sync android

# Build APK
cd android
./gradlew assembleRelease

# Copy to output
cp app/build/outputs/apk/release/app-release-unsigned.apk \
   ../VRPIFA-capacitor.apk

echo "✅ APK created: VRPIFA-capacitor.apk"
```

---

## 📊 Comparación de Métodos

| Característica | PWABuilder | Bubblewrap/TWA | Capacitor |
|---------------|-----------|---------------|-----------|
| **Facilidad** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ |
| **Tiempo** | 5 min | 15 min | 30 min |
| **Configuración** | Online | CLI | Android Studio |
| **Control** | Básico | Medio | Total |
| **Tamaño APK** | ~15MB | ~2MB | ~10MB |
| **APIs Nativas** | No | No | Sí |
| **Play Store** | ✅ | ✅ | ✅ |
| **Actualizaciones** | Fácil | Fácil | Manual |

---

## 🎨 Personalización del APK

### Cambiar Icono
1. Reemplaza archivos en `static/icons/`
2. Regenera APK

### Cambiar Splash Screen
Edita en `manifest.json`:
```json
{
  "background_color": "#0a3d2c",
  "theme_color": "#0a3d2c"
}
```

### Cambiar Nombre de App
En `manifest.json`:
```json
{
  "name": "VRPIFA Tournament Manager",
  "short_name": "VRPIFA"
}
```

---

## 🐛 Solución de Problemas

### PWABuilder da error 404
- Verifica que tu PWA esté accesible públicamente
- Asegúrate de tener HTTPS
- Comprueba que `/manifest.json` funcione

### Bubblewrap: "JDK not found"
```bash
# Verificar instalación
java -version

# Configurar JAVA_HOME
export JAVA_HOME=/ruta/a/tu/jdk
```

### APK no instala en Android
- Activa "Instalar apps desconocidas" en Configuración
- Verifica que el APK esté firmado
- Comprueba arquitectura (ARM/x86)

### Error de firma
```bash
# Regenerar keystore
keytool -genkey -v -keystore nueva.keystore \
  -alias vrpifa -keyalg RSA -keysize 2048 -validity 10000
```

---

## 📱 Publicar en Google Play Store

### 1. Crear Cuenta de Desarrollador
- Ve a https://play.google.com/console
- Paga $25 USD (una sola vez)
- Completa información

### 2. Preparar Assets
Necesitas:
- **Icono**: 512x512 PNG
- **Feature Graphic**: 1024x500 PNG
- **Screenshots**: Al menos 2 (720x1280 o mayor)
- **Descripción**: En español e inglés
- **Política de Privacidad**: URL pública

### 3. Subir APK
1. Create app
2. Production → Create release
3. Upload APK/AAB
4. Llena toda la información
5. Submit for review

### 4. Tiempo de Revisión
- Primera vez: 1-7 días
- Actualizaciones: 1-3 días

---

## ✅ Checklist Final

Antes de publicar, verifica:

- [ ] APK firmado correctamente
- [ ] Funciona en varios dispositivos Android
- [ ] Icono de alta calidad (512x512)
- [ ] Screenshots atractivos
- [ ] Descripción completa
- [ ] Política de privacidad
- [ ] Versión y código únicos
- [ ] PWA funcionando en HTTPS
- [ ] Sin errores de consola

---

## 🎉 ¡Listo!

Con estas 3 opciones puedes convertir tu PWA a APK:

1. **PWABuilder** → Rápido y fácil
2. **Bubblewrap** → Balance perfecto
3. **Capacitor** → Máximo control

**Recomendación:** Empieza con **PWABuilder** para testing, luego usa **Bubblewrap** para producción.

¿Necesitas ayuda? Revisa los archivos de configuración incluidos en el proyecto.
