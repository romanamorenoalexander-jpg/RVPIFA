#!/usr/bin/env python3
"""
VRPIFA Tournament Manager - Demo Data Script
Populates the database with sample data for testing
"""

import sqlite3
from datetime import datetime, timedelta
import random

DATABASE = 'tournament.db'

def populate_demo_data():
    """Populate database with demo data"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    print("🏆 Populating VRPIFA with demo data...")
    
    # Demo teams
    teams_data = [
        ("Real Madrid", "Carlo Ancelotti", 500000000, 85),
        ("FC Barcelona", "Xavi Hernández", 480000000, 82),
        ("Manchester United", "Erik ten Hag", 450000000, 78),
        ("Bayern Munich", "Thomas Tuchel", 470000000, 88),
        ("Liverpool", "Jürgen Klopp", 460000000, 84),
        ("Paris Saint-Germain", "Luis Enrique", 550000000, 80),
        ("Juventus", "Massimiliano Allegri", 420000000, 76),
        ("AC Milan", "Stefano Pioli", 400000000, 79),
        ("Atlético Madrid", "Diego Simeone", 390000000, 83),
        ("Chelsea", "Mauricio Pochettino", 490000000, 77),
        ("Inter Milan", "Simone Inzaghi", 410000000, 81),
        ("Manchester City", "Pep Guardiola", 600000000, 90)
    ]
    
    team_ids = []
    for team in teams_data:
        cursor.execute('''
            INSERT INTO teams (name, coach, budget, morale, user_id)
            VALUES (?, ?, ?, ?, 1)
        ''', team)
        team_ids.append(cursor.lastrowid)
    
    print(f"✅ Created {len(team_ids)} teams")
    
    # Demo players
    positions = ['GK', 'DEF', 'MID', 'FWD']
    player_names = [
        # Goalkeepers
        "Marc-André ter Stegen", "Alisson Becker", "Thibaut Courtois", "Ederson",
        # Defenders
        "Virgil van Dijk", "Antonio Rüdiger", "Marquinhos", "Joao Cancelo",
        "Theo Hernández", "Alphonso Davies", "Alessandro Bastoni", "Kyle Walker",
        # Midfielders
        "Kevin De Bruyne", "Luka Modrić", "Jude Bellingham", "Rodri",
        "Bruno Fernandes", "Federico Valverde", "Frenkie de Jong", "Casemiro",
        "Declan Rice", "Joshua Kimmich", "Pedri", "N'Golo Kanté",
        # Forwards
        "Erling Haaland", "Kylian Mbappé", "Mohamed Salah", "Vinícius Jr.",
        "Robert Lewandowski", "Harry Kane", "Bukayo Saka", "Rafael Leão",
        "Marcus Rashford", "Victor Osimhen", "Dusan Vlahovic", "Phil Foden"
    ]
    
    nationalities = ["ESP", "GER", "BRA", "ARG", "FRA", "ENG", "ITA", "POR", "NED", "BEL"]
    
    player_count = 0
    for i, team_id in enumerate(team_ids):
        # Create 3 players per team
        for j in range(3):
            idx = (i * 3 + j) % len(player_names)
            name = player_names[idx]
            position = positions[idx % len(positions)]
            rating = random.randint(75, 95)
            market_value = rating * 1000000 + random.randint(-200000, 500000)
            salary = market_value * 0.05
            age = random.randint(20, 33)
            nationality = random.choice(nationalities)
            
            cursor.execute('''
                INSERT INTO players (name, position, team_id, rating, market_value, salary, age, nationality, on_market)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (name, position, team_id, rating, market_value, salary, age, nationality, 0 if j < 2 else 1))
            player_count += 1
    
    print(f"✅ Created {player_count} players")
    
    # Demo league
    cursor.execute('''
        INSERT INTO leagues (name, season, status)
        VALUES (?, ?, ?)
    ''', ("Champions League", "2024-2025", "active"))
    league_id = cursor.lastrowid
    
    print(f"✅ Created league: Champions League 2024-2025")
    
    # Initialize standings
    for team_id in team_ids:
        cursor.execute('''
            INSERT INTO standings (league_id, team_id, played, won, drawn, lost, goals_for, goals_against, points)
            VALUES (?, ?, 0, 0, 0, 0, 0, 0, 0)
        ''', (league_id, team_id))
    
    print(f"✅ Initialized standings for {len(team_ids)} teams")
    
    # Demo matches
    match_count = 0
    today = datetime.now()
    
    # Create past matches (last 2 weeks)
    for i in range(10):
        home_team = random.choice(team_ids)
        away_team = random.choice([t for t in team_ids if t != home_team])
        
        match_date = today - timedelta(days=random.randint(1, 14))
        home_score = random.randint(0, 4)
        away_score = random.randint(0, 4)
        
        cursor.execute('''
            INSERT INTO matches (league_id, home_team_id, away_team_id, home_score, away_score, match_date, status, stadium, attendance)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (league_id, home_team, away_team, home_score, away_score, match_date.isoformat(), 
              'completed', 'Stadium Demo', random.randint(40000, 80000)))
        
        match_id = cursor.lastrowid
        
        # Update standings
        # Home team
        cursor.execute('SELECT * FROM standings WHERE league_id = ? AND team_id = ?', (league_id, home_team))
        home_standing = cursor.fetchone()
        
        if home_standing:
            played = home_standing[3] + 1
            won = home_standing[4] + (1 if home_score > away_score else 0)
            drawn = home_standing[5] + (1 if home_score == away_score else 0)
            lost = home_standing[6] + (1 if home_score < away_score else 0)
            goals_for = home_standing[7] + home_score
            goals_against = home_standing[8] + away_score
            points = home_standing[9] + (3 if home_score > away_score else (1 if home_score == away_score else 0))
            
            cursor.execute('''
                UPDATE standings 
                SET played = ?, won = ?, drawn = ?, lost = ?, goals_for = ?, goals_against = ?, points = ?
                WHERE league_id = ? AND team_id = ?
            ''', (played, won, drawn, lost, goals_for, goals_against, points, league_id, home_team))
        
        # Away team
        cursor.execute('SELECT * FROM standings WHERE league_id = ? AND team_id = ?', (league_id, away_team))
        away_standing = cursor.fetchone()
        
        if away_standing:
            played = away_standing[3] + 1
            won = away_standing[4] + (1 if away_score > home_score else 0)
            drawn = away_standing[5] + (1 if away_score == home_score else 0)
            lost = away_standing[6] + (1 if away_score < home_score else 0)
            goals_for = away_standing[7] + away_score
            goals_against = away_standing[8] + home_score
            points = away_standing[9] + (3 if away_score > home_score else (1 if away_score == home_score else 0))
            
            cursor.execute('''
                UPDATE standings 
                SET played = ?, won = ?, drawn = ?, lost = ?, goals_for = ?, goals_against = ?, points = ?
                WHERE league_id = ? AND team_id = ?
            ''', (played, won, drawn, lost, goals_for, goals_against, points, league_id, away_team))
        
        match_count += 1
    
    # Create upcoming matches (next 2 weeks)
    for i in range(8):
        home_team = random.choice(team_ids)
        away_team = random.choice([t for t in team_ids if t != home_team])
        
        match_date = today + timedelta(days=random.randint(1, 14))
        
        cursor.execute('''
            INSERT INTO matches (league_id, home_team_id, away_team_id, match_date, status, stadium)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (league_id, home_team, away_team, match_date.isoformat(), 'scheduled', 'Stadium Demo'))
        
        match_count += 1
    
    print(f"✅ Created {match_count} matches")
    
    # Demo transfers
    for i in range(5):
        players = cursor.execute('SELECT id, team_id FROM players WHERE on_market = 1').fetchall()
        if players:
            player = random.choice(players)
            from_team = player[1]
            to_team = random.choice([t for t in team_ids if t != from_team])
            amount = random.randint(10000000, 100000000)
            
            cursor.execute('''
                INSERT INTO transfers (player_id, from_team_id, to_team_id, amount, status)
                VALUES (?, ?, ?, ?, ?)
            ''', (player[0], from_team, to_team, amount, random.choice(['pending', 'completed'])))
    
    print(f"✅ Created demo transfers")
    
    conn.commit()
    conn.close()
    
    print("\n🎉 Demo data successfully populated!")
    print("🔑 Login with: admin / admin123")
    print("🚀 Run: python app.py")

if __name__ == '__main__':
    populate_demo_data()
