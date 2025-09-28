# Live match page
#Users can view ongoing matches from Cricbuzz API.
#Detailed scorecards, batsmen/bowler info, match status, and venue details shown in real-time.

import streamlit as st
import http.client
import json
import pandas as pd
from streamlit_tile import streamlit_tile

import Constants


class live_match():

 def live_score(self):
         st.title("**:ticket: Live and Recent matches**")
         if 'button1_clicked' not in st.session_state:
             st.session_state.button1_clicked = False

         if st.button("Get latest matches", key="btn1"):
             st.session_state.button1_clicked = True

         if st.session_state.button1_clicked:

             conn = http.client.HTTPSConnection("cricbuzz-cricket.p.rapidapi.com")

             headers = {
                 "x-rapidapi-key": Constants.keys.rapidapi_key,
                 "x-rapidapi-host": Constants.keys.rapidapi_host
             }

             conn.request("GET", "/matches/v1/live", headers=headers)

             res = conn.getresponse()
             data = res.read()

             jsondocs = data.decode("utf-8")
             type(jsondocs)
             # print(jsondocs)

             match_list = json.loads(jsondocs)

             # with open('C:/Users/Murali/PycharmProjects/CricBuzz/js.json', 'r') as file:
             # match_list = dict(json.load(file))
             selectlist = ["Select the match"]
             matchinfodict = {}
             for typeMatches_key in match_list:

                 if typeMatches_key == "typeMatches":
                     typeMatches = match_list.get(typeMatches_key)
                     # print(typeMatches)
                     for typeMatches_key in typeMatches:
                         # print(typeMatches_key)
                         for seriesMatches_key in typeMatches_key:
                             # print(seriesMatches_key)
                             if seriesMatches_key == "seriesMatches":
                                 seriesMatches = typeMatches_key.get('seriesMatches')
                                 # print(seriesMatches)
                                 # print(type(seriesMatches))
                                 # print(seriesMatches.get("seriesAdWrapper"))
                                 for seriesMatches_key in seriesMatches:
                                     # print(seriesMatches_key)
                                     # print(type(seriesMatches_key))
                                     seriesAdWrapper = seriesMatches_key.get("seriesAdWrapper")
                                     if seriesAdWrapper != None:
                                         # print(seriesAdWrapper)
                                         matches = seriesAdWrapper.get("matches")
                                         print(matches)
                                         for mat in matches:
                                             matchinfotemp = {}
                                             # print(mat)
                                             matchDesc = ""
                                             state = ""
                                             team1 = ""
                                             team2 = ""

                                             matchinfo = mat.get('matchInfo')
                                             # print(matchinfo)
                                             for matchinfokey in matchinfo.keys():
                                                 if matchinfokey == "matchDesc":
                                                     matchDesc = matchinfo.get(matchinfokey)
                                                     matchinfotemp['matchDesc'] = matchDesc
                                                 elif matchinfokey == "matchFormat":
                                                     matchFormat = matchinfo.get(matchinfokey)
                                                     matchinfotemp['matchFormat'] = matchFormat
                                                 elif matchinfokey == "state":
                                                     state = matchinfo.get(matchinfokey)
                                                     matchinfotemp['state'] = state
                                                 elif matchinfokey == "status":
                                                     status = matchinfo.get(matchinfokey)
                                                     matchinfotemp['status'] = status
                                                 elif matchinfokey == "matchId":
                                                     matchId = matchinfo.get(matchinfokey)
                                                     matchinfotemp['matchId'] = matchId
                                                 elif matchinfokey == "seriesName":
                                                     seriesName = matchinfo.get(matchinfokey)
                                                     matchinfotemp['seriesName'] = seriesName
                                                 elif matchinfokey == "team1":
                                                     team1dic = matchinfo.get(matchinfokey)
                                                     team1 = team1dic.get('teamName')
                                                     matchinfotemp['team1'] = team1
                                                 elif matchinfokey == "team2":
                                                     team2dic = matchinfo.get(matchinfokey)
                                                     team2 = team2dic.get('teamName')
                                                     matchinfotemp['team2'] = team2
                                                 elif matchinfokey == "venueInfo":
                                                     venueInfodic = matchinfo.get(matchinfokey)
                                                     ground = venueInfodic.get('ground')
                                                     city = venueInfodic.get('city')
                                                     matchinfotemp['ground'] = ground
                                                     matchinfotemp['city'] = city
                                             matchScore = mat.get('matchScore')
                                             if matchScore != None:
                                                 for score in matchScore:
                                                     if score == "team1Score":
                                                         print(matchScore.get(score))
                                                         innings = matchScore.get(score)
                                                         for inn in innings:
                                                             if inn == 'inngs1':
                                                                 inng1 = innings.get(inn)
                                                                 matchinfotemp['team1_inngs1_runs'] = inng1.get('runs')
                                                                 matchinfotemp['team1_inngs1_wickets'] = inng1.get(
                                                                     'wickets')
                                                                 matchinfotemp['team1_inngs1_overs'] = inng1.get(
                                                                     'overs')
                                                             elif inn == 'inngs2':
                                                                 print(inn)
                                                                 inng2 = innings.get(inn)
                                                                 matchinfotemp['team1_inngs2_runs'] = inng2.get('runs')
                                                                 matchinfotemp['team1_inngs2_wickets'] = inng2.get(
                                                                     'wickets')
                                                                 matchinfotemp['team1_inngs2_overs'] = inng2.get(
                                                                     'overs')
                                                     elif score == 'team2Score':
                                                         print(matchScore.get(score))
                                                         innings = matchScore.get(score)
                                                         for inn in innings:
                                                             if inn == 'inngs1':
                                                                 inng1 = innings.get(inn)
                                                                 matchinfotemp['team2_inngs1_runs'] = inng1.get('runs')
                                                                 matchinfotemp['team2_inngs1_wickets'] = inng1.get(
                                                                     'wickets')
                                                                 matchinfotemp['team2_inngs1_overs'] = inng1.get(
                                                                     'overs')
                                                             elif inn == 'inngs2':
                                                                 inng2 = innings.get(inn)
                                                                 matchinfotemp['team2_inngs2_runs'] = inng2.get('runs')
                                                                 matchinfotemp['team2_inngs2_wickets'] = inng2.get(
                                                                     'wickets')
                                                                 matchinfotemp['team2_inngs2_overs'] = inng2.get(
                                                                     'overs')

                                             selectcomponent = team1 + " vs " + team2 + " - " + matchDesc + "(" + state + ")"
                                             # print(selectcomponent)
                                             selectlist.append(selectcomponent)
                                             matchinfodict[selectcomponent] = matchinfotemp
                                         print(selectlist)
                                         print(matchinfodict)

             # selectedmatch= st.selectbox("Available matches :", selectlist[0:6])
             if 'selectedmatch' not in st.session_state:
                 st.session_state.selectedmatch = 'Select the match'

             selectedmatch = st.selectbox("Available matches :", selectlist[0:6],
                                          index=selectlist.index(st.session_state.selectedmatch))

             st.session_state.selectedmatch = selectedmatch

             print(selectedmatch)

             if selectedmatch == 'Select the match':
                 None
             else:

                 matchinfo = matchinfodict.get(selectedmatch)
                 teams = matchinfo.get("team1") + " vs " + matchinfo.get("team2")
                 st.header(teams)

                 st.text("🏆 SERIES : " + matchinfo.get("seriesName"))
                 st.text("📅 MATCH : " + matchinfo.get("matchDesc"))
                 st.text("🏏 FORMAT : " + matchinfo.get("matchFormat"))
                 st.text("🏟 VENUE : " + matchinfo.get("ground"))
                 st.text("🏙 CITY : " + matchinfo.get("city"))
                 st.text("💰 STATUS : " + matchinfo.get("status"))
                 st.text("⌚ STATE : " + matchinfo.get("state"))

                 st.subheader(":bar_chart:  Current Score")

                 col1, col2 = st.columns(2)

                 scores_team1 = ""
                 scores_team2 = ""
                 team1_inn1 = ''
                 team1_inn2 = ''
                 if matchinfo.get('team1_inngs1_runs') != None:
                     team1_inn1 = 'Innings1:' + str(matchinfo.get('team1_inngs1_runs')) + "/" + str(
                         matchinfo.get('team1_inngs1_wickets')) + "(" + str(
                         matchinfo.get('team1_inngs1_overs')) + " overs)"
                     scores_team1 = team1_inn1
                     if matchinfo.get('team1_inngs2_runs') != None:
                         team1_inn2 = 'Innings2:' + str(matchinfo.get('team1_inngs2_runs')) + "/" + str(matchinfo.get(
                             'team1_inngs2_wickets')) + "(" + str(matchinfo.get('team1_inngs2_overs')) + " overs)"
                         scores_team1 = team1_inn1 + '|' + team1_inn2
                 else:
                     scores_team1 = 'Yet to bat'

                 team2_inn1 = ''
                 team2_inn2 = ''
                 if matchinfo.get('team2_inngs1_runs') != None:
                     team2_inn1 = 'Innings1:' + str(matchinfo.get('team2_inngs1_runs')) + "/" + str(matchinfo.get(
                         'team2_inngs1_wickets')) + "(" + str(matchinfo.get('team2_inngs1_overs')) + " overs)"
                     scores_team2 = team2_inn1
                     if matchinfo.get('team1_inngs2_runs') != None:
                         team2_inn2 = 'Innings2:' + str(matchinfo.get('team2_inngs2_runs')) + "/" + str(matchinfo.get(
                             'team2_inngs2_wickets')) + "(" + str(matchinfo.get('team2_inngs2_overs')) + " overs)"
                         scores_team2 = team2_inn1 + '|' + team2_inn2
                 else:
                     scores_team2 = 'Yet to bat'

                 left, right = st.columns(2)
                 col1.write(matchinfo.get("team1"))
                 col2.write(matchinfo.get("team2"))
                 button1 = left.button(scores_team1, key=f"button_{matchinfo['matchId']}_1", width="stretch")
                 button2 = right.button(scores_team2, key=f"button_{matchinfo['matchId']}_2", width="stretch")

                 print("Matchid:", matchinfo.get("matchId"))
                 conn.request("GET", "/mcenter/v1/" + str(matchinfo.get("matchId")) + "/scard", headers=headers)
                 res = conn.getresponse()
                 data = res.read()
                 jsondocs = data.decode("utf-8")
                 print(jsondocs)
                 scorecard = json.loads(jsondocs)
                 try:
                     if button1:
                         innings1_batsmen = scorecard['scorecard'][0]['batsman']
                         if innings1_batsmen != None:
                             df_batsmen_1 = pd.DataFrame(innings1_batsmen,
                                                         columns=['name', 'runs', 'balls', 'fours', 'sixes', 'strkrate',
                                                                  'outdec'])
                             df_batsmen_1 = df_batsmen_1.rename(
                                 columns={"name": "Player Name", "runs": "Runs Scored", "strkrate": "Strike Rate",
                                          "outdec": "Out Description"
                                     , "balls": "Balls", "fours": "Fours", "sixes": "Sixes"})
                             # print(df_batsmen_1)
                             st.write("Innings1-" + matchinfo.get("team1") + " Batting")
                             st.write(df_batsmen_1)
                             innings1_bowl = scorecard['scorecard'][0]['bowler']
                             innings1_bowl = pd.DataFrame(innings1_bowl,
                                                          columns=['name', 'overs', 'maidens', 'wickets', 'runs',
                                                                   'economy',
                                                                   'dots'])
                             innings1_bowl = innings1_bowl.rename(
                                 columns={"name": "Player Name", "dots": "Dot balls", "overs": "Overs",
                                          "maidens": "Maidens",
                                          "wickets": "Wickets", "runs": "Runs", "economy": "Economy"})

                             st.write("Innings1-" + matchinfo.get("team2") + " Bowling")
                             st.write(innings1_bowl)
                             if matchinfo.get("matchFormat") == "TEST":
                                 innings2_batsmen = scorecard['scorecard'][2]['batsman']
                                 if innings2_batsmen != None:
                                     df_batsmen_1 = pd.DataFrame(innings2_batsmen,
                                                                 columns=['name', 'runs', 'balls', 'fours', 'sixes',
                                                                          'strkrate',
                                                                          'outdec'])
                                     df_batsmen_1 = df_batsmen_1.rename(
                                         columns={"name": "Player Name", "runs": "Runs Scored",
                                                  "strkrate": "Strike Rate",
                                                  "outdec": "Out Description"
                                             , "balls": "Balls", "fours": "Fours", "sixes": "Sixes"})
                                     # print(df_batsmen_1)
                                     st.write("Innings2-" + matchinfo.get("team1") + " Batting")
                                     st.write(df_batsmen_1)
                                     innings1_bowl = scorecard['scorecard'][2]['bowler']
                                     innings1_bowl = pd.DataFrame(innings1_bowl,
                                                                  columns=['name', 'overs', 'maidens', 'wickets',
                                                                           'runs',
                                                                           'economy',
                                                                           'dots'])
                                     innings1_bowl = innings1_bowl.rename(
                                         columns={"name": "Player Name", "dots": "Dot balls", "overs": "Overs",
                                                  "maidens": "Maidens",
                                                  "wickets": "Wickets", "runs": "Runs", "economy": "Economy"})

                                     st.write("Innings2-" + matchinfo.get("team2") + " Bowling")
                                     st.write(innings1_bowl)
                             else:
                                 print("Yet to bat")
                             # st.write(matchinfo.get("team1")," Yet to bat....")
                 except Exception as e:
                     print(e)

                 try:
                     if button2:
                         innings1_batsmen = scorecard['scorecard'][1]['batsman']
                         if innings1_batsmen != None:
                             df_batsmen_1 = pd.DataFrame(innings1_batsmen,
                                                         columns=['name', 'runs', 'balls', 'fours', 'sixes', 'strkrate',
                                                                  'outdec'])
                             df_batsmen_1 = df_batsmen_1.rename(
                                 columns={"name": "Player Name", "runs": "Runs Scored", "strkrate": "Strike Rate",
                                          "outdec": "Out Description"
                                     , "balls": "Balls", "fours": "Fours", "sixes": "Sixes"})
                             # print(df_batsmen_1)
                             st.write("Innings1-" + matchinfo.get("team2") + " Batting")
                             st.write(df_batsmen_1)
                             innings1_bowl = scorecard['scorecard'][1]['bowler']
                             innings1_bowl = pd.DataFrame(innings1_bowl,
                                                          columns=['name', 'overs', 'maidens', 'wickets', 'runs',
                                                                   'economy',
                                                                   'dots'])
                             innings1_bowl = innings1_bowl.rename(
                                 columns={"name": "Player Name", "dots": "Dot balls", "overs": "Overs",
                                          "maidens": "Maidens",
                                          "wickets": "Wickets", "runs": "Runs", "economy": "Economy"})

                             st.write("Innings1-" + matchinfo.get("team1") + " Bowling")
                             st.write(innings1_bowl)
                             if matchinfo.get("matchFormat") == "TEST":
                                 innings2_batsmen = scorecard['scorecard'][3]['batsman']
                                 if innings2_batsmen != None:
                                     df_batsmen_1 = pd.DataFrame(innings2_batsmen,
                                                                 columns=['name', 'runs', 'balls', 'fours', 'sixes',
                                                                          'strkrate',
                                                                          'outdec'])
                                     df_batsmen_1 = df_batsmen_1.rename(
                                         columns={"name": "Player Name", "runs": "Runs Scored",
                                                  "strkrate": "Strike Rate",
                                                  "outdec": "Out Description"
                                             , "balls": "Balls", "fours": "Fours", "sixes": "Sixes"})
                                     # print(df_batsmen_1)
                                     st.write("Innings2-" + matchinfo.get("team1") + " Batting")
                                     st.write(df_batsmen_1)
                                     innings1_bowl = scorecard['scorecard'][3]['bowler']
                                     innings1_bowl = pd.DataFrame(innings1_bowl,
                                                                  columns=['name', 'overs', 'maidens', 'wickets',
                                                                           'runs',
                                                                           'economy',
                                                                           'dots'])
                                     innings1_bowl = innings1_bowl.rename(
                                         columns={"name": "Player Name", "dots": "Dot balls", "overs": "Overs",
                                                  "maidens": "Maidens",
                                                  "wickets": "Wickets", "runs": "Runs", "economy": "Economy"})

                                     st.write("Innings2-" + matchinfo.get("team2") + " Bowling")
                                     st.write(innings1_bowl)
                         else:
                             print("Yet to bat")
                             st.write(matchinfo.get("team2"), " Yet to bat....")
                 except Exception as e:
                     print(e)













