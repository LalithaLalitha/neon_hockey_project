# Neon Air Hockey (Django + Channels)

Real-time two-player Neon Air Hockey with user login/registration, rooms, glowing HTML5 Canvas GUI, particle bursts, screen shake, and power-ups.

## Setup & Run

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # Mac/Linux:
   source venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run migrations:
   ```bash
   python manage.py migrate
   ```

4. Start the server:
   ```bash
   python manage.py runserver
   ```

5. Play with two players:
   - Open `http://127.0.0.1:8000` in a normal browser window -> Sign up as `player1` -> join room `arena1`.
   - Open `http://127.0.0.1:8000` in an Incognito/Private window -> Sign up as `player2` -> join room `arena1`.
