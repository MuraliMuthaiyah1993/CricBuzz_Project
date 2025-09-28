from PIL.ImageChops import constant

import Constants

class search_player():
    import Constants
    def player_data_list(self,player):
        import requests

        url = "https://cricbuzz-cricket.p.rapidapi.com/stats/v1/player/search"

        querystring = {"plrN": player}

        headers = {
            "x-rapidapi-key": Constants.keys.rapidapi_key,
            "x-rapidapi-host": Constants.keys.rapidapi_host
        }

        response = requests.get(url, headers=headers, params=querystring)
        print(response.json())
        return response.json()

    def player_gen_info(self, player_id):
        import requests
        import requests

        url = "https://cricbuzz-cricket.p.rapidapi.com/stats/v1/player/"+str(player_id)

        headers = {
             "x-rapidapi-key": Constants.keys.rapidapi_key,
            "x-rapidapi-host": Constants.keys.rapidapi_host
        }

        response = requests.get(url, headers=headers)

        print(response.json())
        return response.json()

    def player_bat(self, player_id):
        import requests

        url = "https://cricbuzz-cricket.p.rapidapi.com/stats/v1/player/"+str(player_id)+"/batting"

        headers = {
             "x-rapidapi-key": Constants.keys.rapidapi_key,
            "x-rapidapi-host": Constants.keys.rapidapi_host
        }

        response = requests.get(url, headers=headers)

        print(response.json())
        return response.json()

    def player_bowl(self, player_id):
        import requests

        url = "https://cricbuzz-cricket.p.rapidapi.com/stats/v1/player/"+str(player_id)+"/bowling"

        headers = {
            "x-rapidapi-key": Constants.keys.rapidapi_key,
            "x-rapidapi-host": Constants.keys.rapidapi_host
        }

        response = requests.get(url, headers=headers)

        print(response.json())

        return response.json()