from sqlite3 import Connection

import streamlit as st
from streamlit import columns
import searchplayer as sp
import pandas as pd
import Constants
import DB_API as api
class sql_analysis():


  def load_show (self):

      st.title(" :ticket: Cricket SQL Analysis")
      st.write("Data base query questions")
      sql_questions = st.selectbox("Select Player", Constants.keys.sqlquestionlist)

      st.markdown("""
               <style>
               div.stButton > button {
                   margin-top: 28px;  /* adjust this value to align button vertically */
               }
               </style>
               """, unsafe_allow_html=True)
      if sql_questions=="Get all players who represent India.":
          #HitAPI
          hit=api.db_API()
          player_team=hit.team_player_list_india()
          print(type(player_team))
          player_team_data = dict(player_team).get('player')
          print(player_team_data)
          india_players = pd.DataFrame(player_team_data, columns=['id', 'name', 'battingStyle', 'bowlingStyle'])
          idplayers = india_players['id']
          team_role=[]
          for id in idplayers:
              if str(id).isnumeric():
                  commoninfo = sp.search_player.player_gen_info(self,str(id))

                  tempfile={}
                  tempfile['id'] = id
                  tempfile['Role']= commoninfo.get("role")
                  tempfile['Team'] = commoninfo.get("intlTeam")
                  team_role.append(tempfile)
          india_players_id = pd.DataFrame(team_role, columns=['id', 'Role', 'Team'])
          india_players_merged = pd.merge(india_players, india_players_id, on='id', how='inner')
          india_players_merged.fillna('N/A', inplace=True)
          #st.write(df_merged)
          #Connect DB clear and load data
          connection =api.db_API.db_connect(self)
          if connection.is_connected():
              cursor = connection.cursor()
              if not india_players_merged.empty:
                  for dummy, row in india_players_merged.iterrows():
                      #id, full_name, batting_style,bowling_style,role,country
                      data_to_insert=(int(row['id']),row['name'],row['battingStyle'],row['bowlingStyle'],row['Role'],row['Team'])
                      print(data_to_insert)
                      cursor.execute(Constants.keys.indiaplayer_delete)
                      connection.commit()
                      cursor.execute(Constants.keys.indiaplayer_insert, data_to_insert)
                      connection.commit()
              indian_players_1=cursor.execute(Constants.keys.indiaplayer_insert)
              indian_players = pd.DataFrame(indian_players_1)
              indian_players = pd.read_sql(Constants.keys.indiaplayer_select, connection)
              st.write("Data base query questions")
              st.write(indian_players)






          #Get data from DB
          #Show the data




