class commonmethods():
    def css_tabcolour(self,st):
        custom_css = """
        <style>
/* Tab container background */
div[data-testid="stTabs"] > div {
    background-color: #1fa83c10;  /* light transparent green */
    padding: 10px;
    border-radius: 8px;
}

/* Inactive tabs */
button[data-baseweb="tab"] {
    background-color: #1fa83c; /* Cricbuzz green */
    color: white;
    border-radius: 5px 5px 0 0;
    margin-right: 4px;
    padding: 8px 16px;
    font-weight: bold;
    border: none;
        """

        st.markdown(custom_css, unsafe_allow_html=True)