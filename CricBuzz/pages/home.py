#Home page helps to launch the application with all required modules

import streamlit as st
import live_match as live
import searchplayer as player
import common_utils as cmn
import player_stats as ps
import SQL_analysis as sql

class home():

 cmn=cmn.commonmethods()
 st.title(":cricket: Cricbuzz")
 st.set_page_config(page_title="Cricbuzz", layout="wide")

 tab1, tab2, tab3, tab4 ,tab5 = st.tabs(["Home","Live Match", "Top Player Stats", "SQL Analytics","CRUD Operations"])
 cmn.css_tabcolour(st)
 # tab1-Home
 # tab1-Live Match
 # tab1-Top Player Status
 # tab1-SQL Analysis
 # tab1- CURD Operations
 with tab1:
     st.title("Pages")
     st.markdown("""
         -  ⚡ Live match - Help to get the live and Recent matches details
         - 📊 Top Player Status- Get the player details 
         - 🔍 SQL Analysis-
         - 🛠 CRUD Operations""")
 with tab2:
     lvmt = live.live_match()
     lvmt.live_score()
 with tab3:
     playerdata=ps.playerinfo()
     playerdata.player_list()
 with tab4:
     sql=sql.sql_analysis()
     sql.load_show()











