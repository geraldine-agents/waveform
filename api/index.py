from http.server import BaseHTTPRequestHandler
import pandas as pd
import plotly.express as px
import os

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        csv_path = os.path.join(os.path.dirname(__file__), '..', 'raw_comercial.csv')
        df = pd.read_csv(csv_path, encoding='utf-16', engine='python', on_bad_lines='skip')

        fig = px.line(df, y=['Voie0', 'Voie1'], title='Voie0 and Voie1')
        fig.update_layout(width=1000, height=600)
        html = fig.to_html(full_html=True, include_plotlyjs='cdn')

        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(html.encode())
