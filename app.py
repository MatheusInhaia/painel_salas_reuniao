import dash
import os
import threading
import time
import webbrowser
from components.layout import create_layout
from callbacks.dash_callbacks import register_callbacks


app = dash.Dash(
    __name__,
    suppress_callback_exceptions=True,
    assets_folder=os.path.join(os.path.dirname(__file__), "assets")
)
app.layout = create_layout()
register_callbacks(app)

def open_browser():
    time.sleep(1)
    webbrowser.open("http://127.0.0.1:8050")

if __name__ == "__main__":
    threading.Thread(target=open_browser).start()
    app.run(debug=False, port=8050, host="127.0.0.1", use_reloader=False)