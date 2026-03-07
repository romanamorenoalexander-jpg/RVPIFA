#!/bin/bash
# VRPIFA Tournament Manager - Quick Start Script

echo "🏆 VRPIFA Tournament Manager - Starting..."
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python found: $(python3 --version)"

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip is not installed. Please install pip."
    exit 1
fi

echo "✅ pip found: $(pip3 --version)"
echo ""

# Install dependencies if needed
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    echo "📥 Installing dependencies..."
    pip install -r requirements.txt
else
    echo "📦 Activating virtual environment..."
    source venv/bin/activate
fi

echo ""
echo "🚀 Starting VRPIFA Tournament Manager..."
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  📱 PWA ready for mobile installation"
echo "  🌐 Access at: http://localhost:5000"
echo ""
echo "  👤 Default admin credentials:"
echo "     Username: admin"
echo "     Password: admin123"
echo ""
echo "  📲 To install on mobile:"
echo "     1. Open http://YOUR_IP:5000 on phone"
echo "     2. Chrome: Menu → Add to Home Screen"
echo "     3. Safari: Share → Add to Home Screen"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Get local IP
LOCAL_IP=$(hostname -I | awk '{print $1}')
if [ ! -z "$LOCAL_IP" ]; then
    echo "🔗 Your local network address: http://$LOCAL_IP:5000"
    echo ""
fi

# Start the application
python3 app.py
