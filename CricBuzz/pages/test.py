import json
import pandas as pd

with open('C:/Users/Murali/PycharmProjects/CricBuzz/js.json', 'r') as file:
    match_list = dict(json.load(file))
    selectlist = []
    matchinfodict={}
    for typeMatches_key in match_list:

             if typeMatches_key == "typeMatches":
                 typeMatches = match_list.get(typeMatches_key)
                 #print(typeMatches)
                 for typeMatches_key in typeMatches:
                     # print(typeMatches_key)
                     for seriesMatches_key in typeMatches_key:
                         # print(seriesMatches_key)
                         if seriesMatches_key == "seriesMatches":
                             seriesMatches = typeMatches_key.get('seriesMatches')
                             #print(seriesMatches)
                             # print(type(seriesMatches))
                             # print(seriesMatches.get("seriesAdWrapper"))
                             for seriesMatches_key in seriesMatches:
                                 #print(seriesMatches_key)
                                 # print(type(seriesMatches_key))
                                 seriesAdWrapper = seriesMatches_key.get("seriesAdWrapper")
                                 if seriesAdWrapper != None:
                                     matches = seriesAdWrapper.get("matches")
                                     for mat in matches:
                                         matchinfotemp = {}
                                         print(mat)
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
                                             elif matchinfokey == "seriesName":
                                                 seriesName = matchinfo.get(matchinfokey)
                                                 matchinfotemp['seriesName'] = seriesName
                                             elif matchinfokey == "team1":
                                                 team1dic = matchinfo.get(matchinfokey)
                                                 team1 = team1dic.get('teamName')
                                             elif matchinfokey == "team2":
                                                 team2dic = matchinfo.get(matchinfokey)
                                                 team2 = team2dic.get('teamName')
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
                                                     innings=matchScore.get(score)
                                                     for inn in innings:
                                                         if inn == 'inngs1':
                                                             inng1 = innings.get(inn)
                                                             matchinfotemp['team1_inngs1_runs'] = inng1.get('runs')
                                                             matchinfotemp['team1_inngs1_wickets'] = inng1.get(
                                                                 'wickets')
                                                             matchinfotemp['team1_inngs1_overs'] = inng1.get('overs')
                                                         elif inn == 'inngs2':
                                                             inng2 = score.get(inn)
                                                             matchinfotemp['team1_inngs2_runs'] = inng2.get('runs')
                                                             matchinfotemp['team1_inngs2_wickets'] = inng2.get(
                                                                 'wickets')
                                                             matchinfotemp['team1_inngs2_overs'] = inng2.get('overs')
                                                 elif score == 'team2Score':
                                                     print(matchScore.get(score))
                                                     innings = matchScore.get(score)
                                                     for inn in innings:
                                                         if inn == 'inngs1':
                                                             inng1 = innings.get(inn)
                                                             matchinfotemp['team2_inngs1_runs'] = inng1.get('runs')
                                                             matchinfotemp['team2_inngs1_wickets'] = inng1.get('wickets')
                                                             matchinfotemp['team2_inngs1_overs'] = inng1.get('overs')
                                                         elif inn == 'inngs2':
                                                             inng2 = score.get(inn)
                                                             matchinfotemp['team2_inngs2_runs'] = inng2.get('runs')
                                                             matchinfotemp['team2_inngs2_wickets'] = inng2.get('wickets')
                                                             matchinfotemp['team2_inngs2_overs'] = inng2.get('overs')

                                         selectcomponent = team1 + " vs " + team2 + " - " + matchDesc + "(" + state + ")"
                                         # print(selectcomponent)
                                         selectlist.append(selectcomponent)
                                         matchinfodict[selectcomponent] = matchinfotemp
                                     print(selectlist)
                                     print("--")
                                     print(matchinfodict)

