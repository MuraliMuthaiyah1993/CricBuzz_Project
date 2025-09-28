# Live match page
#Users can view ongoing matches from Cricbuzz API.
#Detailed scorecards, batsmen/bowler info, match status, and venue details shown in real-time.

import streamlit as st
import http.client
import json
import pandas as pd
from streamlit_tile import streamlit_tile
import ranking as rankobj
class topplayerslist():

  def ranking_list (self,tab2):
         st.title(" :ticket: Top Team and Player Ranking ")
         st.write("Select The Filter")
         filter1=['Select','Teams','Batsmen','Bowlers','Allrounders']
         filter1Checkbox = st.selectbox("Category:",filter1)
         filter2 = ['Select', 'Test', 'ODI', 'T20']
         filter2Checkbox = st.selectbox("Format:",filter2)

         print(filter1Checkbox)
         print(filter2Checkbox)
         if 'get_rank_clicked' not in st.session_state:
                 st.session_state.get_rank_clicked = False

         if st.button("Get Stats", key="rankbtn"):
                 st.session_state.get_rank_clicked = True

         if st.session_state.get_rank_clicked:
                 ranks=rankobj.ranks.rank(self,filter1Checkbox,filter2Checkbox)
                 ranklist = json.loads(ranks)
                 bat_rank = ranklist['rank']
                 df_batsmen_rank = pd.DataFrame(bat_rank, columns=['rank', 'name', 'country', 'points', 'rating'])
                 df_batsmen_rank=df_batsmen_rank.rename(
                     columns={'rank': "Rank", 'name': 'Name', 'country': 'Country', 'points': 'Points',
                              'rating': 'Rating'})
                 st.write(df_batsmen_rank)
                 st.session_state.get_rank_clicked = False









