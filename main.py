from Classes.WebScraper import WebScraper
from Classes.WinProbabiltyDataContainer import WinProbabiltyDataContainer
from Classes.SubstitutionDataContainer import SubstitutionDataContainer

from Lookups.Players import Players

import matplotlib.pyplot as plt

def main():

    # initialize the web scraper with a URL
    url = "https://site.web.api.espn.com/apis/site/v2/sports/basketball/nba/summary?region=us&lang=en&contentorigin=espn&event=401809986"
    scrapper = WebScraper(url)

    #save the content to a file
    scrapper.fetch_content()
    scrapper.convert_to_json()
    scrapper.save_to_file("output.json")

    playerLookup = Players("output.json")
    playerLookup.load_data()
    print(playerLookup.players)

    player = playerLookup.players["Reed Sheppard"]

    winProbData = WinProbabiltyDataContainer("401809986", "output.json")
    winProbData.load_data()

    subData = SubstitutionDataContainer("401809986", "output.json", player)
    subData.load_data()

    # Plotting the win probabilities
    times = [dp.time for dp in winProbData.arrayDataPoints]
    home_probs = [dp.homeWinProb for dp in winProbData.arrayDataPoints]
    away_probs = [dp.awayWinProb for dp in winProbData.arrayDataPoints]

    sub_in_times = [dp.time for dp in subData.subInDataPoints]
    sub_out_times = [dp.time for dp in subData.subOutDataPoints]

    # plt.plot(times, home_probs, label='Home Team Win Probability', color='blue')
    plt.plot(times, away_probs, label='Away Team Win Probability', color='red')
    plt.scatter(sub_in_times, [0.5]*len(sub_in_times), label='Substitutions In', color='green', marker='^')
    # draw vertical lines for substitutions (covering full y-range 0..1)
    plt.vlines(sub_in_times, ymin=0, ymax=1, colors='green', linestyles='--', label='Substitutions In')
    plt.vlines(sub_out_times, ymin=0, ymax=1, colors='orange', linestyles='-.', label='Substitutions Out')
    plt.xlabel('Time')
    plt.ylabel('Win Probability')
    plt.title('Home Team Win Probability Over Time')
    plt.legend()
    plt.grid()
    plt.show()

if __name__ == "__main__":
    main()