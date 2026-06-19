# ⚽ IYTE Halisaha Matchmaker System

This is a terminal-based smart matchmaking and recruitment simulation system designed for local football (Halı Saha) matches. It is developed as a term project for the **CENG113M (Spring 2025-2026)** course.

##  Features
* Interactive Menu:** Users can choose between being a player looking for a team or a team manager looking for a missing player.
* Input Validation:** Prevents crashes by forcing correct positions (`Goalkeeper`, `Defender`, `Midfielder`, `Forward`) and valid skill ratings (`1-10`).
* Persistent Memory Pool:** If a player cannot find a matching team, the system automatically saves that player into the available pool for future searches.
* Selection Logic:** If multiple matches are found, the user can select exactly which team/player they want to interact with.

##  Object-Oriented Programming (OOP) Concepts Used
* Classes & Objects:** Utilizes `Player`, `Team`, and `HalisahaSystem` classes to handle data efficiently.
* Methods:** Custom behavioral methods are used to encapsulate input filtering and matchmaking math without using external database structures.

##  How to Run
1. Make sure you have Python installed on your computer.
2. Download `app.py` from this repository.
3. Open your terminal/command prompt in the file directory and run:
   ```bash
   python app.py
