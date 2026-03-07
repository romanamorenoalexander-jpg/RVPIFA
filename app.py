<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <meta name="theme-color" content="#0a3d2c">
    <meta name="description" content="Gestión profesional de torneos y ligas deportivas">
    <meta name="apple-mobile-web-app-capable" content="yes">
    <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
    
    <title>VRPIFA - Tournament Manager</title>
    
    <!-- PWA Manifest -->
    <link rel="manifest" href="/manifest.json">
    
    <!-- Icons -->
    <link rel="icon" type="image/png" sizes="192x192" href="/static/icons/icon-192.png">
    <link rel="apple-touch-icon" href="/static/icons/icon-192.png">
    
    <!-- Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@400;500;600;700;800;900&family=DM+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
    
    <style>
        :root {
            /* Stadium Colors */
            --field-green: #0a3d2c;
            --grass-bright: #15d673;
            --line-white: #f8fffe;
            --scoreboard-yellow: #ffd500;
            --ref-red: #ff3b3b;
            --sky-blue: #4a90e2;
            
            /* Depth */
            --shadow-subtle: 0 2px 8px rgba(0, 0, 0, 0.08);
            --shadow-medium: 0 4px 16px rgba(0, 0, 0, 0.12);
            --shadow-strong: 0 8px 32px rgba(0, 0, 0, 0.16);
            --shadow-glow: 0 0 20px rgba(21, 214, 115, 0.3);
            
            /* Fonts */
            --font-display: 'Barlow Condensed', sans-serif;
            --font-body: 'DM Sans', sans-serif;
        }
        
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: var(--font-body);
            background: linear-gradient(135deg, #0a1f1a 0%, var(--field-green) 100%);
            color: var(--line-white);
            min-height: 100vh;
            overflow-x: hidden;
        }
        
        /* Animated Background Pattern */
        body::before {
            content: '';
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background-image: 
                repeating-linear-gradient(90deg, transparent, transparent 48px, rgba(21, 214, 115, 0.03) 48px, rgba(21, 214, 115, 0.03) 50px);
            pointer-events: none;
            z-index: 0;
            animation: grassSlide 20s linear infinite;
        }
        
        @keyframes grassSlide {
            0% { transform: translateX(0); }
            100% { transform: translateX(50px); }
        }
        
        /* Loading Screen */
        #loading-screen {
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: var(--field-green);
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 9999;
            transition: opacity 0.5s, visibility 0.5s;
        }
        
        #loading-screen.hidden {
            opacity: 0;
            visibility: hidden;
        }
        
        .loader {
            width: 60px;
            height: 60px;
            border: 4px solid rgba(255, 255, 255, 0.1);
            border-top-color: var(--grass-bright);
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }
        
        @keyframes spin {
            to { transform: rotate(360deg); }
        }
        
        /* Header */
        header {
            position: relative;
            background: rgba(10, 61, 44, 0.95);
            backdrop-filter: blur(10px);
            border-bottom: 2px solid var(--grass-bright);
            padding: 1rem;
            box-shadow: var(--shadow-medium);
            z-index: 100;
        }
        
        .header-content {
            max-width: 1400px;
            margin: 0 auto;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .logo {
            display: flex;
            align-items: center;
            gap: 0.75rem;
        }
        
        .logo-icon {
            width: 40px;
            height: 40px;
            background: linear-gradient(135deg, var(--grass-bright), var(--sky-blue));
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-family: var(--font-display);
            font-weight: 900;
            font-size: 1.5rem;
            color: var(--field-green);
            box-shadow: var(--shadow-glow);
        }
        
        .logo-text {
            font-family: var(--font-display);
            font-weight: 900;
            font-size: 1.5rem;
            letter-spacing: -0.5px;
            text-transform: uppercase;
        }
        
        .user-info {
            display: flex;
            align-items: center;
            gap: 1rem;
        }
        
        .user-avatar {
            width: 36px;
            height: 36px;
            background: var(--grass-bright);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 700;
            color: var(--field-green);
        }
        
        /* Navigation */
        nav {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(10px);
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
            padding: 0.5rem 1rem;
            position: sticky;
            top: 0;
            z-index: 99;
        }
        
        .nav-content {
            max-width: 1400px;
            margin: 0 auto;
            display: flex;
            gap: 0.5rem;
            overflow-x: auto;
            scrollbar-width: none;
        }
        
        .nav-content::-webkit-scrollbar {
            display: none;
        }
        
        .nav-btn {
            font-family: var(--font-display);
            font-weight: 700;
            font-size: 1rem;
            padding: 0.75rem 1.5rem;
            background: transparent;
            color: rgba(255, 255, 255, 0.7);
            border: none;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.3s;
            white-space: nowrap;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        
        .nav-btn:hover {
            background: rgba(255, 255, 255, 0.1);
            color: var(--line-white);
        }
        
        .nav-btn.active {
            background: var(--grass-bright);
            color: var(--field-green);
            box-shadow: var(--shadow-glow);
        }
        
        /* Main Container */
        main {
            position: relative;
            max-width: 1400px;
            margin: 0 auto;
            padding: 2rem 1rem;
            z-index: 1;
        }
        
        .section {
            display: none;
            animation: fadeInUp 0.5s ease-out;
        }
        
        .section.active {
            display: block;
        }
        
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        /* Cards */
        .card {
            background: rgba(255, 255, 255, 0.08);
            backdrop-filter: blur(20px);
            border: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 16px;
            padding: 1.5rem;
            margin-bottom: 1.5rem;
            box-shadow: var(--shadow-medium);
            transition: all 0.3s;
        }
        
        .card:hover {
            transform: translateY(-4px);
            box-shadow: var(--shadow-strong);
            border-color: var(--grass-bright);
        }
        
        .card-header {
            font-family: var(--font-display);
            font-weight: 800;
            font-size: 1.75rem;
            margin-bottom: 1rem;
            letter-spacing: -0.5px;
            text-transform: uppercase;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .badge {
            font-size: 0.75rem;
            padding: 0.25rem 0.75rem;
            background: var(--grass-bright);
            color: var(--field-green);
            border-radius: 20px;
            font-weight: 700;
        }
        
        /* Stats Grid */
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 1rem;
            margin-bottom: 2rem;
        }
        
        .stat-card {
            background: linear-gradient(135deg, rgba(21, 214, 115, 0.1), rgba(74, 144, 226, 0.1));
            border: 2px solid rgba(255, 255, 255, 0.1);
            border-radius: 12px;
            padding: 1.5rem;
            text-align: center;
            position: relative;
            overflow: hidden;
        }
        
        .stat-card::before {
            content: '';
            position: absolute;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: radial-gradient(circle, rgba(255, 255, 255, 0.1) 0%, transparent 70%);
            animation: pulse 3s ease-in-out infinite;
        }
        
        @keyframes pulse {
            0%, 100% { transform: scale(1); opacity: 0.5; }
            50% { transform: scale(1.1); opacity: 0.8; }
        }
        
        .stat-value {
            font-family: var(--font-display);
            font-weight: 900;
            font-size: 3rem;
            line-height: 1;
            color: var(--grass-bright);
            text-shadow: 0 0 20px rgba(21, 214, 115, 0.5);
            position: relative;
            z-index: 1;
        }
        
        .stat-label {
            font-size: 0.875rem;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-top: 0.5rem;
            opacity: 0.8;
            font-weight: 600;
            position: relative;
            z-index: 1;
        }
        
        /* Table */
        .table-container {
            overflow-x: auto;
            border-radius: 12px;
            background: rgba(255, 255, 255, 0.05);
        }
        
        table {
            width: 100%;
            border-collapse: collapse;
            font-family: var(--font-body);
        }
        
        thead {
            background: rgba(21, 214, 115, 0.15);
        }
        
        th {
            font-family: var(--font-display);
            font-weight: 800;
            text-transform: uppercase;
            font-size: 0.875rem;
            letter-spacing: 1px;
            padding: 1rem;
            text-align: left;
            border-bottom: 2px solid var(--grass-bright);
        }
        
        td {
            padding: 1rem;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        tr:hover {
            background: rgba(21, 214, 115, 0.08);
        }
        
        .team-cell {
            display: flex;
            align-items: center;
            gap: 0.75rem;
        }
        
        .team-logo {
            width: 32px;
            height: 32px;
            background: var(--grass-bright);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 700;
            color: var(--field-green);
            font-size: 0.875rem;
        }
        
        /* Match Card */
        .match-card {
            background: rgba(255, 255, 255, 0.08);
            border: 2px solid rgba(255, 255, 255, 0.1);
            border-radius: 16px;
            padding: 1.5rem;
            margin-bottom: 1rem;
            transition: all 0.3s;
        }
        
        .match-card:hover {
            border-color: var(--grass-bright);
            box-shadow: var(--shadow-glow);
        }
        
        .match-header {
            font-size: 0.875rem;
            opacity: 0.7;
            margin-bottom: 1rem;
            text-transform: uppercase;
            letter-spacing: 1px;
        }
        
        .match-teams {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 1rem;
        }
        
        .match-team {
            flex: 1;
            text-align: center;
        }
        
        .match-team-name {
            font-family: var(--font-display);
            font-weight: 700;
            font-size: 1.25rem;
            margin-bottom: 0.5rem;
        }
        
        .match-vs {
            font-family: var(--font-display);
            font-weight: 900;
            font-size: 2rem;
            color: var(--scoreboard-yellow);
            text-shadow: 0 0 10px rgba(255, 213, 0, 0.5);
        }
        
        .match-score {
            font-family: var(--font-display);
            font-weight: 900;
            font-size: 3rem;
            color: var(--grass-bright);
            line-height: 1;
        }
        
        /* Buttons */
        .btn {
            font-family: var(--font-display);
            font-weight: 700;
            padding: 0.875rem 1.75rem;
            border: none;
            border-radius: 10px;
            cursor: pointer;
            transition: all 0.3s;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            font-size: 1rem;
        }
        
        .btn-primary {
            background: var(--grass-bright);
            color: var(--field-green);
            box-shadow: 0 4px 16px rgba(21, 214, 115, 0.3);
        }
        
        .btn-primary:hover {
            background: #12c165;
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(21, 214, 115, 0.4);
        }
        
        .btn-secondary {
            background: rgba(255, 255, 255, 0.1);
            color: var(--line-white);
            border: 2px solid rgba(255, 255, 255, 0.3);
        }
        
        .btn-secondary:hover {
            background: rgba(255, 255, 255, 0.15);
            border-color: var(--grass-bright);
        }
        
        /* Forms */
        .form-group {
            margin-bottom: 1.5rem;
        }
        
        label {
            display: block;
            font-weight: 600;
            margin-bottom: 0.5rem;
            font-size: 0.875rem;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        
        input, select, textarea {
            width: 100%;
            padding: 0.875rem 1rem;
            background: rgba(255, 255, 255, 0.08);
            border: 2px solid rgba(255, 255, 255, 0.15);
            border-radius: 10px;
            color: var(--line-white);
            font-family: var(--font-body);
            font-size: 1rem;
            transition: all 0.3s;
        }
        
        input:focus, select:focus, textarea:focus {
            outline: none;
            border-color: var(--grass-bright);
            background: rgba(255, 255, 255, 0.12);
            box-shadow: 0 0 0 3px rgba(21, 214, 115, 0.2);
        }
        
        /* Auth Screen */
        .auth-container {
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 2rem;
        }
        
        .auth-card {
            max-width: 400px;
            width: 100%;
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(20px);
            border: 2px solid rgba(255, 255, 255, 0.2);
            border-radius: 20px;
            padding: 2.5rem;
            box-shadow: var(--shadow-strong);
        }
        
        .auth-logo {
            text-align: center;
            margin-bottom: 2rem;
        }
        
        .auth-logo-icon {
            width: 80px;
            height: 80px;
            margin: 0 auto 1rem;
            background: linear-gradient(135deg, var(--grass-bright), var(--sky-blue));
            border-radius: 20px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-family: var(--font-display);
            font-weight: 900;
            font-size: 2.5rem;
            color: var(--field-green);
            box-shadow: var(--shadow-glow);
        }
        
        .auth-title {
            font-family: var(--font-display);
            font-weight: 900;
            font-size: 2rem;
            text-align: center;
            margin-bottom: 0.5rem;
            text-transform: uppercase;
        }
        
        .auth-subtitle {
            text-align: center;
            opacity: 0.7;
            margin-bottom: 2rem;
        }
        
        /* Responsive */
        @media (max-width: 768px) {
            .stats-grid {
                grid-template-columns: repeat(2, 1fr);
            }
            
            .stat-value {
                font-size: 2rem;
            }
            
            .match-teams {
                flex-direction: column;
                gap: 1.5rem;
            }
            
            .match-vs {
                font-size: 1.5rem;
            }
            
            table {
                font-size: 0.875rem;
            }
            
            th, td {
                padding: 0.75rem 0.5rem;
            }
        }
        
        /* Utilities */
        .hidden {
            display: none !important;
        }
        
        .mt-1 { margin-top: 0.5rem; }
        .mt-2 { margin-top: 1rem; }
        .mt-3 { margin-top: 1.5rem; }
        .mb-1 { margin-bottom: 0.5rem; }
        .mb-2 { margin-bottom: 1rem; }
        .mb-3 { margin-bottom: 1.5rem; }
        
        .text-center { text-align: center; }
        .text-right { text-align: right; }
    </style>
</head>
<body>
    <!-- Loading Screen -->
    <div id="loading-screen">
        <div class="loader"></div>
    </div>

    <!-- Auth Screen -->
    <div id="auth-screen" class="auth-container hidden">
        <div class="auth-card">
            <div class="auth-logo">
                <div class="auth-logo-icon">V</div>
                <h1 class="auth-title">VRPIFA</h1>
                <p class="auth-subtitle">Tournament Manager</p>
            </div>
            
            <form id="login-form">
                <div class="form-group">
                    <label for="username">Usuario</label>
                    <input type="text" id="username" required autocomplete="username">
                </div>
                
                <div class="form-group">
                    <label for="password">Contraseña</label>
                    <input type="password" id="password" required autocomplete="current-password">
                </div>
                
                <button type="submit" class="btn btn-primary" style="width: 100%;">
                    Iniciar Sesión
                </button>
                
                <p class="text-center mt-2" style="opacity: 0.7; font-size: 0.875rem;">
                    Usuario demo: <strong>admin</strong> / Contraseña: <strong>admin123</strong>
                </p>
            </form>
        </div>
    </div>

    <!-- Main App -->
    <div id="main-app" class="hidden">
        <!-- Header -->
        <header>
            <div class="header-content">
                <div class="logo">
                    <div class="logo-icon">V</div>
                    <span class="logo-text">VRPIFA</span>
                </div>
                
                <div class="user-info">
                    <div class="user-avatar" id="user-avatar">U</div>
                    <button class="btn btn-secondary" onclick="logout()" style="padding: 0.5rem 1rem; font-size: 0.875rem;">
                        Salir
                    </button>
                </div>
            </div>
        </header>

        <!-- Navigation -->
        <nav>
            <div class="nav-content">
                <button class="nav-btn active" onclick="showSection('overview')">Inicio</button>
                <button class="nav-btn" onclick="showSection('leagues')">Ligas</button>
                <button class="nav-btn" onclick="showSection('matches')">Partidos</button>
                <button class="nav-btn" onclick="showSection('teams')">Equipos</button>
                <button class="nav-btn" onclick="showSection('players')">Jugadores</button>
                <button class="nav-btn" onclick="showSection('market')">Mercado</button>
                <button class="nav-btn" onclick="showSection('stats')">Estadísticas</button>
            </div>
        </nav>

        <!-- Main Content -->
        <main>
            <!-- Overview Section -->
            <section id="overview-section" class="section active">
                <div class="stats-grid" id="overview-stats"></div>
                
                <div class="card">
                    <div class="card-header">
                        Próximos Partidos
                        <span class="badge">En vivo</span>
                    </div>
                    <div id="upcoming-matches"></div>
                </div>
                
                <div class="card">
                    <div class="card-header">Últimas Transferencias</div>
                    <div id="recent-transfers"></div>
                </div>
            </section>

            <!-- Leagues Section -->
            <section id="leagues-section" class="section">
                <div class="card">
                    <div class="card-header">
                        Ligas Activas
                        <button class="btn btn-primary" onclick="showCreateLeagueModal()">
                            + Nueva Liga
                        </button>
                    </div>
                    <div id="leagues-list"></div>
                </div>
                
                <div class="card">
                    <div class="card-header">Tabla de Posiciones</div>
                    <div id="standings-table"></div>
                </div>
            </section>

            <!-- Matches Section -->
            <section id="matches-section" class="section">
                <div class="card">
                    <div class="card-header">
                        Calendario de Partidos
                        <button class="btn btn-primary" onclick="showCreateMatchModal()">
                            + Nuevo Partido
                        </button>
                    </div>
                    <div id="matches-list"></div>
                </div>
            </section>

            <!-- Teams Section -->
            <section id="teams-section" class="section">
                <div class="card">
                    <div class="card-header">
                        Todos los Equipos
                        <button class="btn btn-primary" onclick="showCreateTeamModal()">
                            + Nuevo Equipo
                        </button>
                    </div>
                    <div id="teams-list"></div>
                </div>
            </section>

            <!-- Players Section -->
            <section id="players-section" class="section">
                <div class="card">
                    <div class="card-header">Plantilla de Jugadores</div>
                    <div class="table-container">
                        <table id="players-table">
                            <thead>
                                <tr>
                                    <th>Jugador</th>
                                    <th>Equipo</th>
                                    <th>Posición</th>
                                    <th>Rating</th>
                                    <th>Valor</th>
                                </tr>
                            </thead>
                            <tbody></tbody>
                        </table>
                    </div>
                </div>
            </section>

            <!-- Market Section -->
            <section id="market-section" class="section">
                <div class="card">
                    <div class="card-header">Mercado de Transferencias</div>
                    <div id="market-players"></div>
                </div>
            </section>

            <!-- Stats Section -->
            <section id="stats-section" class="section">
                <div class="card">
                    <div class="card-header">Estadísticas Generales</div>
                    <div id="general-stats"></div>
                </div>
                
                <div class="card">
                    <div class="card-header">Máximos Goleadores</div>
                    <div class="table-container">
                        <table id="top-scorers-table">
                            <thead>
                                <tr>
                                    <th>#</th>
                                    <th>Jugador</th>
                                    <th>Equipo</th>
                                    <th>Rating</th>
                                </tr>
                            </thead>
                            <tbody></tbody>
                        </table>
                    </div>
                </div>
            </section>
        </main>
    </div>

    <!-- Service Worker Registration -->
    <script src="/static/js/app.js"></script>
</body>
</html>
