import numpy as np
import json

class WinProbabiltyDataContainer:
    def __init__(self, playID, jsonPath):
        
        # store the game playID (used as the prefix for point playId values)
        self.playID = playID
        self.jsonPath = jsonPath
        self.arrayDataPoints = []

    def _compute_time_from_playid(self, play_id_val):
        """Compute seconds into game from a concatenated playId value.

        Strips the game id prefix (e.g. "40180998610" -> 10) and
        falls back to 0 on parse errors — matches the logic used in
        `SubstitutionDataContainer._compute_time_from_playid`.
        """
        game_id_str = str(self.playID)
        play_id_str = str(play_id_val)

        if play_id_str.startswith(game_id_str):
            seconds_str = play_id_str[len(game_id_str):]
            if seconds_str == "":
                return 0
            try:
                return int(seconds_str)
            except ValueError:
                try:
                    return int(play_id_str)
                except Exception:
                    return 0
        else:
            try:
                return int(play_id_str)
            except Exception:
                return 0

    def load_data(self):

        #processing
        with open(self.jsonPath, "r", encoding="utf-8") as file:
            data = json.load(file)
            data_points = data.get("winprobability", [])

            # game id as string (used to strip prefix)
            game_id_str = str(self.playID)

            for point in data_points:
                # playId in the JSON is a concatenation of the game playID and seconds into game,
                # e.g. game 401809986 at 10 seconds -> "40180998610"
                play_id_val = point.get("playId")
                # compute seconds using helper
                time = self._compute_time_from_playid(play_id_val)
                homeWinProb = float(point.get("homeWinPercentage", 0))
                awayWinProb = 1 - homeWinProb

                # create and store a DataPoint for later use
                dp = DataPoint(time, homeWinProb, awayWinProb)
                self.arrayDataPoints.append(dp)

class DataPoint:
    def __init__(self, time, homeWinProb, awayWinProb):
        self.time = time
        self.homeWinProb = homeWinProb
        self.awayWinProb = awayWinProb

    def __str__(self):
        return f"Time: {self.time}, Home Win Probability: {self.homeWinProb}, Away Win Probability: {self.awayWinProb}"