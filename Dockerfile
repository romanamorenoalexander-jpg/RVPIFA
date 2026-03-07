#!/bin/bash
# VRPIFA - Script Automatizado para Generar APK con Capacitor

echo "🏗️  VRPIFA Tournament Manager - APK Builder (Capacitor)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

# Check Node.js
if ! command -v node &> /dev/null; then
    echo -e "${RED}❌ Node.js no está instalado.${NC}"
    echo "Instala desde: https://nodejs.org/"
    exit 1
fi

echo -e "${GREEN}✅ Node.js: $(node --version)${NC}"

# Check npm
if ! command -v npm &> /dev/null; then
    echo -e "${RED}❌ npm no está instalado.${NC}"
    exit 1
fi

echo -e "${GREEN}✅ npm: $(npm --version)${NC}"
echo ""

# Initialize npm if needed
if [ ! -f "package.json" ]; then
    echo "📦 Inicializando npm..."
    npm init -y
fi

# Install Capacitor if needed
echo "📦 Instalando Capacitor..."
npm install @capacitor/core @capacitor/cli @capacitor/android

# Initialize Capacitor if needed
if [ ! -f "capacitor.config.json" ]; then
    echo ""
    echo "🔧 Inicializando Capacitor..."
    
    npx cap init "VRPIFA Tournament Manager" "com.vrpifa.tournament" --web-dir=templates
fi

echo ""
echo -e "${GREEN}✅ Capacitor configurado${NC}"

# Add Android platform if needed
if [ ! -d "android" ]; then
    echo ""
    echo "📱 Agregando plataforma Android..."
    npx cap add android
    
    if [ $? -ne 0 ]; then
        echo -e "${RED}❌ Error al agregar plataforma Android${NC}"
        echo "Verifica que Android Studio esté instalado"
        exit 1
    fi
fi

echo ""
echo -e "${GREEN}✅ Plataforma Android agregada${NC}"

# Copy web assets
echo ""
echo "📋 Copiando archivos web..."
npx cap copy android

echo ""
echo "🔄 Sincronizando proyecto..."
npx cap sync android

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  🔨 Construyendo APK"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Build APK using Gradle
cd android

echo "Construyendo APK con Gradle..."
echo "(Esto puede tardar varios minutos...)"
echo ""

./gradlew assembleRelease

if [ $? -ne 0 ]; then
    echo -e "${RED}❌ Error al construir APK${NC}"
    cd ..
    exit 1
fi

cd ..

# Find and copy APK
APK_PATH="android/app/build/outputs/apk/release/app-release-unsigned.apk"

if [ -f "$APK_PATH" ]; then
    cp "$APK_PATH" ./VRPIFA-Capacitor.apk
    
    APK_SIZE=$(du -h VRPIFA-Capacitor.apk | cut -f1)
    
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo -e "  ${GREEN}✅ APK CREADO EXITOSAMENTE${NC}"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo ""
    echo -e "📱 APK: ${GREEN}VRPIFA-Capacitor.apk${NC}"
    echo -e "📊 Tamaño: ${GREEN}$APK_SIZE${NC}"
    echo ""
    echo -e "${YELLOW}⚠️  NOTA: Este APK no está firmado${NC}"
    echo ""
    echo "Para firmarlo:"
    echo "  1. Genera una keystore:"
    echo "     keytool -genkey -v -keystore release.keystore \\"
    echo "       -alias vrpifa -keyalg RSA -keysize 2048 -validity 10000"
    echo ""
    echo "  2. Firma el APK:"
    echo "     jarsigner -verbose -sigalg SHA256withRSA \\"
    echo "       -digestalg SHA-256 -keystore release.keystore \\"
    echo "       VRPIFA-Capacitor.apk vrpifa"
    echo ""
    echo "  3. Alinea el APK:"
    echo "     zipalign -v 4 VRPIFA-Capacitor.apk VRPIFA-signed.apk"
    echo ""
else
    echo -e "${RED}❌ No se encontró el APK${NC}"
    echo "Busca en: android/app/build/outputs/apk/release/"
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  📲 Para desarrollo rápido"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Abrir en Android Studio:"
echo "  npx cap open android"
echo ""
echo "Luego en Android Studio:"
echo "  Build → Generate Signed Bundle/APK → APK"
echo ""
echo -e "${GREEN}🎉 ¡Listo!${NC}"
echo ""
