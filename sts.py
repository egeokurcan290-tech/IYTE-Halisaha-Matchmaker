# CENG113M - Best Project Competition
# Project: Halisaha Match & Player Finder System 
# Mehmet Ege Okurcan
#320103021




class Player:

    """Class representing a football player looking for a team."""

    def __init__(self, name, position, skill_level):

        self.name = name

        self.position = position.capitalize()  # Automatically capitalize first letter for consistency

        self.skill_level = int(skill_level)



class Team:

    """Class representing a team looking for missing players."""

    def __init__(self, team_name, missing_position, required_skill):

        self.team_name = team_name

        self.missing_position = missing_position.capitalize()

        self.required_skill = int(required_skill)



class HalisahaSystem:

    """Main system to handle user choices and match players with teams."""

    def __init__(self):

        # Memory storage using standard Python lists

        self.available_players = [

            Player("Arda", "Forward", 8),

            Player("Mehmet", "Defender", 6),

            Player("Ege", "Goalkeeper", 9),

            Player("Burak", "Midfielder", 7),

            Player('Messi', 'Forward', 10)

        ]

        self.available_teams = [

            Team("Altay", "Goalkeeper", 7),

            Team("Karsiyaka", "Forward", 8),

            Team("Göztepe", "Defender", 5)

        ]

        # Allowed positions for exact input validation

        self.valid_positions = ["Goalkeeper", "Defender", "Midfielder", "Forward"]



    def get_valid_position(self):

        """Helper function to force the user to enter a correct football position."""

        while True:

            position = input("Enter position (Goalkeeper/Defender/Midfielder/Forward): ").strip().capitalize()

            if position in self.valid_positions:

                return position

            print(f" Invalid position! Please choose from: {', '.join(self.valid_positions)}")



    def get_valid_skill(self):

        """Helper function to force the user to enter a valid integer between 1 and 10."""

        while True:

            skill_input = input("Enter skill level (1-10): ").strip()

            # Check if the input is a number and within the valid range

            if skill_input.isdigit():

                skill = int(skill_input)

                if 1 <= skill <= 10:

                    return skill

            print(" Invalid input! Please enter a valid number between 1 and 10.")



    def find_team_for_player(self):

        """Option 1: A single player is looking for a team to join."""

        print("\n--- ENTER YOUR PLAYER DETAILS ---")

        name = input("Enter your name: ").strip()

        while not name:

            name = input("Name cannot be empty. Enter your name: ").strip()

           

        position = self.get_valid_position()

        skill = self.get_valid_skill()

       

        user_player = Player(name, position, skill)

        print(f"\n[+] Searching teams that need a {user_player.position} (Min Skill: <= {user_player.skill_level})...")

       

        found = False

        for team in self.available_teams:

            if team.missing_position == user_player.position and user_player.skill_level >= team.required_skill:

                print(f"👉 MATCH FOUND: '{team.team_name}' is looking for you!")

                found = True

               

        # FEATURE: If no team is found, add the player to the available players list

        if not found:

            print("\n[-] Sorry, no matching teams found for your profile right now.")

            print(f"[+] Automatically adding {user_player.name} to the 'Available Players Pool' for future teams!")

            self.available_players.append(user_player)



    def find_player_for_team(self):

        """Option 2: A team manager is looking for a player."""

        print("\n--- ENTER YOUR TEAM DETAILS ---")

        team_name = input("Enter your team name: ").strip()

        while not team_name:

            team_name = input("Team name cannot be empty. Enter team name: ").strip()

           

        position_needed = self.get_valid_position()

        min_skill = self.get_valid_skill()

       

        user_team = Team(team_name, position_needed, min_skill)

        print(f"\n Searching available players for {user_team.team_name}...")

       

        found = False

        for player in self.available_players:

            if player.position == user_team.missing_position and player.skill_level >= user_team.required_skill:

                print(f"👉 MATCH FOUND: {player.name} ({player.position}) - Skill: {player.skill_level} is available!")

                found = True

               

        if not found:

            print(" Sorry, no available players match your criteria right now another time.")

            print(f" Automatically adding '{user_team.team_name}' to the 'Available Teams Pool' for future players!")

            self.available_teams.append(user_team)





# MAIN EXECUTION (The Interactive Menu)



if __name__ == "__main__":

    system = HalisahaSystem()

   

    while True:

        print("\n====================================================")

        print("⚽ WELCOME TO IYTE HALISAHA MATCHMAKER SYSTEM ⚽")

        print("====================================================")

        print("Please choose your current situation:")

        print("1 -> I am a PLAYER looking for a TEAM to play with.")

        print("2 -> I have a TEAM and we are looking for a PLAYER.")

        print("3 -> Exit Program.")

        print("====================================================")

       

        choice = input("Enter your choice (1, 2 or 3): ").strip()

       

        if choice == "1":

            system.find_team_for_player()

        elif choice == "2":

            system.find_player_for_team()

        elif choice == "3":

            print(" Thank you for using IYTE Halisaha Matchmaker. Goodbye!")

            break

        else:

            print(" Invalid choice! Please select 1, 2, or 3.") 