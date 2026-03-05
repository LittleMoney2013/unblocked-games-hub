from flask import Flask, render_template, request, redirect, url_for
import json

app = Flask(__name__)

# Game data from ByePassHub repository
games = [
    {"id": 1, "title": "1v1.LOL", "category": "Battle Royale", "description": "Build and battle in this Fortnite-inspired game", "url": "https://1v1.lol", "popular": True},
    {"id": 2, "title": "Shell Shockers", "category": "Shooter", "description": "Battle other players as egg soldiers", "url": "https://shellshock.io", "popular": True},
    {"id": 3, "title": "Moto X3M", "category": "Racing", "description": "Motorcycle trials with challenging obstacles", "url": "https://motox3m.io", "popular": True},
    {"id": 4, "title": "Fireboy and Watergirl", "category": "Puzzle", "description": "Cooperative puzzle platformer", "url": "https://fireboyandwatergirl.com", "popular": True},
    {"id": 5, "title": "Run 3", "category": "Endless Runner", "description": "Navigate through space tunnels", "url": "https://run3.io", "popular": True},
    {"id": 6, "title": "Five Nights at Freddy's", "category": "Horror", "description": "Survive animatronic creatures", "url": "https://fnaflol.com"},
    {"id": 7, "title": "Slope", "category": "Endless Runner", "description": "Fast-paced ball rolling game", "url": "https://slopegame.io"},
    {"id": 8, "title": "Among Us", "category": "Social Deduction", "description": "Find the impostor among crewmates", "url": "https://amongus-play.online"},
    {"id": 9, "title": "Happy Wheels", "category": "Action", "description": "Ridiculously violent physics-based driving game", "url": "https://happywheelsaz.com"},
    {"id": 10, "title": "Cookie Clicker", "category": "Idle", "description": "Click to bake cookies and build your bakery empire", "url": "https://orteil.dashnet.org/cookieclicker/"},
    {"id": 11, "title": "Krunker", "category": "Shooter", "description": "Fast-paced browser-based FPS game", "url": "https://krunker.io"},
    {"id": 12, "title": "Surviv.io", "category": "Battle Royale", "description": "2D battle royale with multiple game modes", "url": "https://surviv.io"},
    {"id": 13, "title": "Skribbl.io", "category": "Drawing", "description": "Draw and guess words with friends", "url": "https://skribbl.io"},
    {"id": 14, "title": "Slither.io", "category": "Action", "description": "Become the longest snake in the world", "url": "https://slither.io"},
    {"id": 15, "title": "Paper.io 2", "category": "Strategy", "description": "Capture territory and become the biggest paper", "url": "https://paper-io.com"},
]

# Proxy data from ByePassHub repository
proxy_sites = [
    {"id": 1, "name": "Holy Unblocker", "url": "https://holyubofficial.net", "description": "Popular unblocking service with many proxy options", "category": "General"},
    {"id": 2, "name": "Kazwire", "url": "https://kazwire.com", "description": "Fast and reliable proxy with clean interface", "category": "General"},
    {"id": 3, "name": "Hypertabs", "url": "https://hypertabs.cc", "description": "Modern browser with built-in proxy capabilities", "category": "Browser"},
    {"id": 4, "name": "Incognito", "url": "https://incog.dev", "description": "Privacy-focused browsing with strong security", "category": "Privacy"},
    {"id": 5, "name": "Rammerhead", "url": "https://rammerhead.org", "description": "Advanced proxy with dynamic URL encoding", "category": "Advanced"},
    {"id": 6, "name": "Nebula", "url": "https://nebulaproxy.io", "description": "Lightweight proxy with fast loading times", "category": "Lightweight"},
]

def filter_games(query):
    if not query:
        return games
    query = query.lower()
    return [game for game in games if 
            query in game["title"].lower() or 
            query in game["category"].lower() or 
            query in game["description"].lower()]

def filter_proxies(query):
    if not query:
        return proxy_sites
    query = query.lower()
    return [proxy for proxy in proxy_sites if 
            query in proxy["name"].lower() or 
            query in proxy["description"].lower() or 
            query in proxy["category"].lower()]

@app.route('/')
def index():
    search_query = request.args.get('search', '')
    active_tab = request.args.get('tab', 'games')
    
    filtered_games = filter_games(search_query)
    filtered_proxies = filter_proxies(search_query)
    
    categories = list(set(game["category"] for game in games))
    
    return render_template('index.html', 
                          games=filtered_games, 
                          proxies=filtered_proxies, 
                          search_query=search_query,
                          active_tab=active_tab,
                          categories=categories)

@app.route('/play/<int:game_id>')
def play_game(game_id):
    game = next((g for g in games if g["id"] == game_id), None)
    if game:
        return redirect(game["url"])
    return redirect(url_for('index'))

@app.route('/proxy/<int:proxy_id>')
def visit_proxy(proxy_id):
    proxy = next((p for p in proxy_sites if p["id"] == proxy_id), None)
    if proxy:
        return redirect(proxy["url"])
