import streamlit as st
from streamlit import columns

import searchplayer as sp
import pandas as pd
import Constants


class db_API():

    def team_player_list_india(self):
        import requests

        url = "https://cricbuzz-cricket.p.rapidapi.com/teams/v1/2/players"
        headers = {
             "x-rapidapi-key": Constants.keys.rapidapi_key,
             "x-rapidapi-host": Constants.keys.rapidapi_host
        }

        response = requests.get(url, headers=headers)

        print(response.json())
        return response.json()
    def db_connect(self):
        import mysql.connector
        from mysql.connector import Error

        try:
            connection = mysql.connector.connect(
                host='localhost',
                user='root',
                password='root123',
                database='MY_LOCAL'
            )

            if connection.is_connected():
                print("✅ Connected to MySQL database")
                return connection

        except Error as e:
            print("❌ Error while connecting to MySQL:", e)





