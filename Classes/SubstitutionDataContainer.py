import json

class SubstitutionDataContainer:
    def __init__(self, playID, jsonPath, player):
        # store the game playID (used as the prefix for point playId values)
        self.playID = playID
        self.jsonPath = jsonPath
        self.player = player
        self.subOutDataPoints = []
        self.subInDataPoints = []

    def _compute_time_from_playid(self, play_id_val):
        """Compute seconds into game from a concatenated playId value.

        The JSON uses a concatenation of the game id and seconds, e.g.
        game 401809986 at 10 seconds -> "40180998610". This helper
        strips the game id prefix and returns the integer seconds.

        Falls back to sensible defaults (0) on parse errors.
        """
        game_id_str = str(self.playID)
        play_id_str = str(play_id_val)

        # If the play id starts with the game id, strip the prefix
        if play_id_str.startswith(game_id_str):
            seconds_str = play_id_str[len(game_id_str):]
            if seconds_str == "":
                return 0
            try:
                return int(seconds_str)
            except ValueError:
                # fallback: try parsing the whole value
                try:
                    return int(play_id_str)
                except Exception:
                    return 0
        else:
            # fallback: try to interpret the value as seconds directly
            try:
                return int(play_id_str)
            except Exception:
                return 0

    def load_data(self):

        #processing
        with open(self.jsonPath, "r", encoding="utf-8") as file:
            data = json.load(file)
            data_points = data.get("plays", [])

            # game id as string (used to strip prefix)
            game_id_str = str(self.playID)

            for point in data_points:
                #if not subsitution, skip
                dp_type = point.get("type")
                if dp_type.get("text") != "Substitution":
                    continue

                #if does not involve player, skip
                dp_participants = point.get("participants", [])
                dp_athletes = [p.get("athlete").get("id") for p in dp_participants]
                if self.player not in dp_athletes:
                    continue

                # playId in the JSON is a concatenation of the game playID and seconds into game,
                # e.g. game 401809986 at 10 seconds -> "40180998610"
                play_id_val = point.get("id")
                # compute seconds using helper method
                time = self._compute_time_from_playid(play_id_val)

                #identify player in and out
                if self.player == dp_athletes[1]:
                    dp_out = DataPoint(time, "out")
                    self.subOutDataPoints.append(dp_out)
                else:
                    dp_in = DataPoint(time, "in")
                    self.subInDataPoints.append(dp_in)


class DataPoint:
    def __init__(self, time, action):
        self.time = time
        self.action = action
