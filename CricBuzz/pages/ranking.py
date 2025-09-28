class ranks():
    def rank(self,player_cat,format):
        import http.client

        conn = http.client.HTTPSConnection("cricbuzz-cricket.p.rapidapi.com")

        headers = {
            'x-rapidapi-key': "8d7ee1176bmsh8e568c8e57e88dbp16e3bfjsn85007766d8c2",
            'x-rapidapi-host': "cricbuzz-cricket.p.rapidapi.com"
        }

        conn.request("GET", "/stats/v1/rankings/"+str(player_cat).lower()+"?formatType="+str(format).lower(), headers=headers)
        res = conn.getresponse()
        data = res.read()

        print(data.decode("utf-8"))
        return data.decode("utf-8")