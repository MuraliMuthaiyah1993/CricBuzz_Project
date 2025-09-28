class keys():
    rapidapi_key="b3ad4d0017msh2968d661efb8ca0p12c6bfjsn3b1ef566cd0b"
    rapidapi_host="cricbuzz-cricket.p.rapidapi.com"
    sqlquestionlist=["Get all players who represent India.",
                     "Show all cricket matches that were played in the last Few days.",
                     "List the top 10 highest run scorers in ODI cricket.",
                     "Display all cricket venues that have a seating capacity of more than 50,000 spectators.",
                     "Calculate how many matches each team has won.",
                     "Count how many players belong to each playing role.",
                     "Highest individual batting score achieved in each cricket format.",
                     "Show all cricket series that started in the year 2024.",
                     "Find all-rounder players who have scored more than 1000 runs AND taken more than 50 wickets.",
                     "Get details of the last 20 completed matches.",
                     "Compare each player's performance across different cricket formats.",
                     "Compare each player's performance across different cricket formats.",
                     "Identify batting partnerships where two consecutive batsmen.",
                     "Examine bowling performance at different venues.",
                     "Identify players who perform exceptionally well in close matches.",
                     "Track how players' batting performance changes over different years.",
                     "Investigate whether winning the toss gives teams an advantage in winning matches.",
                     "Find the most economical bowlers in limited-overs cricket.",
                     "Determine which batsmen are most consistent in their scoring.",
                     "Analyze how many matches each player has played in different cricket formats and their batting average in each format."
                     "Create a comprehensive performance ranking system for players.",
                     "Build a head-to-head match prediction analysis between teams.",
                     "Analyze recent player form and momentum.",
                     "Study successful batting partnerships to identify the best player combinations.",
                      "Perform a time-series analysis of player performance evolution."]
    indiaplayer_delete = "delete from players"
    indiaplayer_insert = """
                  INSERT INTO players (id, full_name, batting_style,bowling_style,role,country)
                  VALUES (%s, %s, %s,%s, %s, %s)"""
    indiaplayer_select="Select * from players"
