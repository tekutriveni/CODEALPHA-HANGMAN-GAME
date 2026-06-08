# ================================================================
#  HANGMAN GAME — Flask Web Edition
#  Author    : [Your Name]
#  Internship: CodeAlpha Python Programming Internship — Task 1
#  GitHub    : github.com/[YourUsername]/CodeAlpha_HangmanGame
#  Run       : python app.py  then open http://localhost:5000
# ================================================================

import random
from flask import Flask, render_template, request, jsonify, session

app = Flask(__name__)
app.secret_key = "codealpha_hangman_2024"

# ── Word Bank (20 words per category) ───────────────────────────
WORD_BANK = {
    "Technology": [
        ("python","A popular programming language"),
        ("algorithm","Step-by-step problem solving"),
        ("compiler","Converts source code to machine code"),
        ("keyboard","Primary computer input device"),
        ("database","Organised collection of structured data"),
        ("recursion","A function that calls itself"),
        ("bandwidth","Rate of data transfer"),
        ("debugging","Finding and fixing code errors"),
        ("variable","A container that stores data values"),
        ("function","A reusable block of code"),
        ("interface","A boundary between two systems"),
        ("iteration","Repeating a process multiple times"),
        ("framework","A structure for building software"),
        ("encryption","Process of encoding data securely"),
        ("protocol","Set of rules for data communication"),
        ("syntax","Rules that define a programming language"),
        ("parameter","A variable passed into a function"),
        ("exception","An error that disrupts normal flow"),
        ("inheritance","OOP — class derives from another"),
        ("abstraction","Hiding complex details from the user"),
    ],
    "Animals": [
        ("elephant","Largest land animal"),
        ("dolphin","Intelligent ocean mammal"),
        ("chameleon","Reptile that changes colour"),
        ("flamingo","Pink bird standing on one leg"),
        ("cheetah","Fastest land animal"),
        ("platypus","Egg-laying duck-billed mammal"),
        ("gorilla","Largest living primate"),
        ("penguin","Flightless Antarctic bird"),
        ("crocodile","Large reptile with powerful jaws"),
        ("butterfly","Insect with colourful wings"),
        ("kangaroo","Australian marsupial with a pouch"),
        ("octopus","Eight-armed ocean creature"),
        ("pangolin","Scaly mammal that rolls into a ball"),
        ("wolverine","Fierce small predator of cold forests"),
        ("albatross","Seabird with the longest wingspan"),
        ("capybara","World's largest rodent"),
        ("narwhal","Arctic whale with a long tusk"),
        ("axolotl","Amphibian that can regenerate limbs"),
        ("komodo","World's largest lizard"),
        ("mandrill","Colourful-faced primate"),
    ],
    "Nature": [
        ("volcano","Mountain that erupts lava"),
        ("rainbow","Colourful arc after rain"),
        ("glacier","Slow-moving mass of ice"),
        ("avalanche","Sudden snow flow down a slope"),
        ("monsoon","Seasonal heavy rainfall"),
        ("tsunami","Giant ocean wave from earthquake"),
        ("hurricane","Powerful tropical storm"),
        ("stalactite","Rock hanging from cave ceiling"),
        ("tundra","Treeless Arctic biome"),
        ("mangrove","Coastal tree with tangled roots"),
        ("sinkhole","Ground that collapses into a cavity"),
        ("permafrost","Permanently frozen ground layer"),
        ("geothermal","Heat energy from inside the Earth"),
        ("equinox","Day and night are equal length"),
        ("solstice","Longest or shortest day of year"),
        ("lagoon","Shallow body of water near coast"),
        ("fjord","Narrow sea inlet between cliffs"),
        ("savanna","Tropical grassland with scattered trees"),
        ("estuary","Where river meets the sea"),
        ("moraine","Ridge of rock left by glacier"),
    ],
    "Science": [
        ("gravity","Force pulling objects together"),
        ("molecule","Smallest unit of a compound"),
        ("photon","A particle of light"),
        ("neutron","Neutral particle in atom nucleus"),
        ("osmosis","Water movement through membrane"),
        ("catalyst","Speeds up a chemical reaction"),
        ("electrode","Conductor for electric current"),
        ("chromosome","Carries genetic information"),
        ("mitosis","Cell division producing identical cells"),
        ("entropy","Measure of disorder in a system"),
        ("isotope","Same element different neutron count"),
        ("refraction","Bending of light through a medium"),
        ("antibody","Protein that fights infections"),
        ("electron","Negatively charged particle in atom"),
        ("ecosystem","Community of organisms in environment"),
        ("diffusion","Particles spread from high to low"),
        ("amplitude","Height of a wave from centre"),
        ("frequency","Number of wave cycles per second"),
        ("hypothesis","Testable prediction in an experiment"),
        ("wavelength","Distance between two wave peaks"),
    ],
}

# ── Difficulty ───────────────────────────────────────────────────
DIFFICULTY = {
    "easy":   {"name": "Easy",   "lives": 8, "timer": 0},
    "medium": {"name": "Medium", "lives": 6, "timer": 0},
    "hard":   {"name": "Hard",   "lives": 4, "timer": 30},
}

# ── Ranks — Bronze starts at 0 wins ─────────────────────────────
RANKS = [
    {"name": "Bronze",  "icon": "🥉", "color": "#cd7f32", "min": 0,  "next": 5},
    {"name": "Silver",  "icon": "🥈", "color": "#a8a9ad", "min": 5,  "next": 10},
    {"name": "Gold",    "icon": "🥇", "color": "#f0a500", "min": 10, "next": 20},
    {"name": "Diamond", "icon": "💎", "color": "#5b8dee", "min": 20, "next": 35},
    {"name": "Elite",   "icon": "👑", "color": "#c084fc", "min": 35, "next": 35},
]


def get_rank(wins: int) -> dict:
    for r in reversed(RANKS):
        if wins >= r["min"]:
            is_elite = r["name"] == "Elite"
            earned   = wins - r["min"]
            needed   = r["next"] - r["min"]
            pct      = 100 if is_elite else min(100, round((earned / needed) * 100))
            return {**r, "earned": earned, "needed": needed,
                    "pct": pct, "is_elite": is_elite}
    return {**RANKS[0], "earned": 0, "needed": 5, "pct": 0, "is_elite": False}


def get_pool(category: str) -> list:
    if category == "random":
        return [w for words in WORD_BANK.values() for w in words]
    return WORD_BANK.get(category, [])


def pick_word(category: str) -> tuple:
    """
    FIX: Tracks played words per category using a Set stored in session.
    Words never repeat until ALL words in the pool are exhausted,
    then it resets automatically.
    """
    played_key = f"played_{category}"
    if played_key not in session:
        session[played_key] = []

    pool      = get_pool(category)
    played    = session[played_key]
    remaining = [w for w in pool if w[0] not in played]

    if not remaining:
        # All words used — reset this category
        session[played_key] = []
        remaining = pool[:]

    chosen = random.choice(remaining)
    session[played_key] = session[played_key] + [chosen[0]]
    session.modified = True
    return chosen


def make_stats_response(extra: dict = None) -> dict:
    """Build standard stats payload from session."""
    wins        = session.get("wins", 0)
    losses      = session.get("losses", 0)
    streak      = session.get("streak", 0)
    total_games = session.get("total_games", 0)
    base = {"wins": wins, "losses": losses,
            "streak": streak, "total_games": total_games}
    if extra:
        base.update(extra)
    return base


def get_new_positions(word: str, letter: str) -> list:
    """Return indices where letter appears in word."""
    return [i for i, l in enumerate(word) if l == letter]


# ── Routes ───────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/new_game", methods=["POST"])
def new_game():
    data       = request.get_json()
    difficulty = data.get("difficulty", "medium")
    category   = data.get("category", "random")
    diff_cfg   = DIFFICULTY.get(difficulty, DIFFICULTY["medium"])

    word, hint = pick_word(category)

    session["word"]       = word
    session["hint"]       = hint
    session["guessed"]    = []
    session["wrong"]      = []
    session["lives_left"] = diff_cfg["lives"]
    session["max_lives"]  = diff_cfg["lives"]
    session["difficulty"] = difficulty
    session["category"]   = category
    session["game_over"]  = False

    # Init stats if first game
    for key in ("wins", "losses", "streak", "total_games"):
        session.setdefault(key, 0)

    pool      = get_pool(category)
    played    = session.get(f"played_{category}", [])
    remaining = len([w for w in pool if w[0] not in played])

    return jsonify({
        "word_length":     len(word),
        "hint":            hint,
        "lives":           diff_cfg["lives"],
        "max_lives":       diff_cfg["lives"],
        "timer":           diff_cfg["timer"],
        "category":        category if category != "random" else "Random",
        "difficulty":      diff_cfg["name"],
        "words_remaining": remaining,
        "rank":            get_rank(session["wins"]),
        **make_stats_response(),
    })


@app.route("/api/guess", methods=["POST"])
def guess():
    if session.get("game_over"):
        return jsonify({"error": "Game already over"}), 400

    data   = request.get_json()
    letter = data.get("letter", "").lower().strip()

    # Handle timer timeout signal
    if letter == "__timeout__":
        session["game_over"] = True
        session["losses"]    = session.get("losses", 0) + 1
        session["streak"]    = 0
        session["total_games"] = session.get("total_games", 0) + 1
        session.modified = True
        return jsonify({"word": session.get("word", ""), **make_stats_response()})

    if not letter or len(letter) != 1 or not letter.isalpha():
        return jsonify({"error": "Invalid letter"}), 400

    guessed = session.get("guessed", [])
    wrong   = session.get("wrong", [])

    if letter in guessed or letter in wrong:
        return jsonify({"error": "Already guessed"}), 400

    word    = session["word"]
    lives   = session["lives_left"]
    correct = letter in word

    new_positions = []
    if correct:
        guessed.append(letter)
        session["guessed"] = guessed
        new_positions = get_new_positions(word, letter)
    else:
        wrong.append(letter)
        lives -= 1
        session["wrong"]      = wrong
        session["lives_left"] = lives

    won  = all(l in guessed for l in word)
    lost = lives <= 0
    game_over = won or lost
    result    = None
    rank_data = None

    if game_over:
        session["game_over"]   = True
        session["total_games"] = session.get("total_games", 0) + 1
        if won:
            session["wins"]   = session.get("wins", 0) + 1
            session["streak"] = session.get("streak", 0) + 1
            result    = "win"
            rank_data = get_rank(session["wins"])
        else:
            session["losses"] = session.get("losses", 0) + 1
            session["streak"] = 0
            result = "lose"
        session.modified = True

    return jsonify({
        "correct":       correct,
        "letter":        letter,
        "new_positions": new_positions,
        "guessed":       session["guessed"],
        "wrong":         session["wrong"],
        "lives_left":    lives,
        "max_lives":     session["max_lives"],
        "game_over":     game_over,
        "result":        result,
        "word":          word if game_over else None,
        "rank":          rank_data,
        **make_stats_response(),
    })


@app.route("/api/hint", methods=["POST"])
def hint():
    if session.get("game_over"):
        return jsonify({"error": "Game already over"}), 400

    word    = session["word"]
    guessed = session.get("guessed", [])
    hidden  = [l for l in set(word) if l not in guessed]

    if not hidden:
        return jsonify({"error": "No hidden letters"}), 400

    revealed = random.choice(hidden)
    guessed.append(revealed)
    session["guessed"]    = guessed
    session["lives_left"] = max(0, session["lives_left"] - 1)
    lives = session["lives_left"]

    new_positions = get_new_positions(word, revealed)
    won  = all(l in guessed for l in word)
    lost = lives <= 0
    game_over = won or lost
    result    = None
    rank_data = None

    if game_over:
        session["game_over"]   = True
        session["total_games"] = session.get("total_games", 0) + 1
        if won:
            session["wins"]   = session.get("wins", 0) + 1
            session["streak"] = session.get("streak", 0) + 1
            result    = "win"
            rank_data = get_rank(session["wins"])
        else:
            session["losses"] = session.get("losses", 0) + 1
            session["streak"] = 0
            result = "lose"
        session.modified = True

    return jsonify({
        "correct":       True,
        "hint_letter":   revealed,
        "new_positions": new_positions,
        "guessed":       session["guessed"],
        "wrong":         session.get("wrong", []),
        "lives_left":    lives,
        "max_lives":     session["max_lives"],
        "game_over":     game_over,
        "result":        result,
        "word":          word if game_over else None,
        "rank":          rank_data,
        **make_stats_response(),
    })


@app.route("/api/timeout", methods=["POST"])
def timeout():
    """Called by frontend when hard-mode timer expires."""
    if not session.get("game_over"):
        session["game_over"]   = True
        session["losses"]      = session.get("losses", 0) + 1
        session["streak"]      = 0
        session["total_games"] = session.get("total_games", 0) + 1
        session.modified = True
    return jsonify({"word": session.get("word", ""), **make_stats_response()})


# ── Entry point ──────────────────────────────────────────────────
if __name__ == "__main__":
    import threading, webbrowser
    print("=" * 50)
    print("  HANGMAN — CodeAlpha Internship")
    print("  Opening http://localhost:5000 ...")
    print("=" * 50)
    # Auto-open browser after 1 second (gives Flask time to start)
    threading.Timer(1.0, lambda: webbrowser.open("http://localhost:5000")).start()
    app.run(debug=False)   # debug=False so browser opens only once