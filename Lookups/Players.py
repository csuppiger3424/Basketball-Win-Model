import json

class Players:
    def __init__(self,jsonPath):
        self.players = {}
        self.jsonPath = jsonPath

    def load_data(self):

        #processing
        with open(self.jsonPath, "r", encoding="utf-8") as file:
            data = json.load(file)
            boxscore = data.get("boxscore", [])
            players = boxscore.get("players", [])

            for item in players:
                statistics = item.get("statistics", [])
                for item_stat in statistics:
                    athletes = item_stat.get("athletes")
                    for item_athlete in athletes:
                        athlete = item_athlete.get("athlete", {})                        
                        player_id = athlete.get("id", "")
                        player_name = athlete.get("displayName", "")
                        self.players[player_name] = player_id
        
