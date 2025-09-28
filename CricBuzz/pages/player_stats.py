# Player Status page
#Users can get the player specific data.

import streamlit as st
from streamlit import columns

import searchplayer as sp
import pandas as pd
class playerinfo():
  data_player_id_dict={}
  player_id=""
  def player_list (self):

         list_player_match = ["Select player"]
         st.title(" :ticket: Top Player Statistics ")
         st.write("Search for player")

         st.markdown("""
         <style>
         div.stButton > button {
             margin-top: 28px;  /* adjust this value to align button vertically */
         }
         </style>
         """, unsafe_allow_html=True)
          #Get matching player name
         inputbox, search = st.columns([3, 1])
         inputplayer = inputbox.text_input("Enter player name",width="stretch")
         if 'get_player_clicked' not in st.session_state:
             st.session_state.get_player_clicked = False

         if search.button("Search", key="serchbtn",width="stretch"):
             st.session_state.get_player_clicked = True
         if 'get_player_dpwn' not in st.session_state:
             st.session_state.get_player_dpwn = False

         if st.session_state.get_player_clicked:
             playerlist=sp.search_player()
             list_of_players=playerlist.player_data_list(inputplayer)
             playerdata = list_of_players['player']
             data_player=pd.DataFrame(playerdata,columns=['name','id', 'teamName'])
             data_player["player"]= data_player["name"]+"("+data_player["teamName"]+")"
             print(data_player)

             self.data_player_id_dict=result = dict(zip(data_player['name'], data_player['id']))

             for a in data_player["player"]:
                 list_player_match.append(a)
             print(list_player_match)
             search=list_player_match
         playername_selected=st.selectbox("Select Player", list_player_match)

         #Read Full Player info:
         playername_selected=str(playername_selected).split("(")[0]
         #print(playername_selected)
         #print(data_player_id_dict)
         player_id= self.data_player_id_dict.get(playername_selected)
         print(player_id)

         #Get common info
         commoninfo=sp.search_player.player_gen_info(self,player_id)


         #req_info=commoninfo
         #print(req_info)
         #info=pd.DataFrame(req_info,columns=['id','bat','bowl','name','role','birthPlace','intlTeam','teams'])
         if playername_selected!="Select player":
             st.header("👤 Player Info:" + str(commoninfo.get("name")))
             st.text("🏆 Name : " + str(commoninfo.get("name")))
             st.text("💼 Role : " + str(commoninfo.get("role")))
             st.text("🏏 Batting : " + str(commoninfo.get("bat")))
             st.text("🏏 Bowling : " + str(commoninfo.get("bowl")))
             st.text("🏙 International Team : " + str(commoninfo.get("intlTeam")))
             st.text("🏙 Teams Played : " + str(commoninfo.get("teams")))
             #st.image(commoninfo.get("image"), caption="Player Image")
             if commoninfo != None:
                 profile = commoninfo["appIndex"]
                 profilelink=profile.get('webURL')
             st.markdown("["+str(profilelink)+"]("+str(profilelink)+")")




         if playername_selected != "Select player":
             # Get Batting info
             battingstats = []
             countbat=0
             countball=0
             try:
                 battinginfo = sp.search_player.player_bat(self, player_id)
                 rows = [row["values"] for row in battinginfo["values"]]
                 battingstats = pd.DataFrame(rows, columns=battinginfo["headers"])
                 countbat=countbat+1
             except Exception as e:
                 print(e)

             # Get Bowling info
             bowlinginfo = []
             try:
                 bowlinginfo = sp.search_player.player_bat(self, player_id)
                 rows = [row["values"] for row in bowlinginfo["values"]]
                 bowlingstats = pd.DataFrame(rows, columns=bowlinginfo["headers"])
                 countball=countball +1
             except Exception as e:
                 print(e)

             #print(countbat)
             #print(countbat)
             if countbat>=1 or countball>=1:
                 if "Bat" in (commoninfo.get("role")):
                     if countbat >=1:
                       st.header("Batting stats")
                       st.write(battingstats)
                     if countball >=1:
                       st.header("Bowling stats")
                       st.write(bowlingstats)
                 elif "Bow" in (commoninfo.get("role")):
                     if countball >=1:
                       st.header("Bowling stats")
                       st.write(bowlingstats)
                     if countbat >=1:
                       st.header("Batting stats")
                       st.write(battingstats)
















