from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([
    html.H1("Mining Analytics Dashboard"),
    html.Div("Placeholder for Dash App")
])

if __name__ == '__main__':
    app.run_server(debug=True, host='0.0.0.0', port=8050)
