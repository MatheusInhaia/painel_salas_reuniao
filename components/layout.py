from dash import html, dcc
from config import SALAS


def create_layout():
    return html.Div([

        #  CONTEÚDO PRINCIPAL
        html.Div([

            # Background
            html.Div([], style={
                "backgroundImage": "url('/assets/background.jpg')",
                "backgroundSize": "contain",
                "backgroundRepeat": "no-repeat",
                "backgroundPosition": "center",
                "width": "100%",
                "height": "100px",
            }),

            # Relógio
            html.Div(
                id="clock",
                style={
                    "width": "100%",
                    "textAlign": "center",
                    "marginTop": "0px",
                    "color": "white",
                    "fontFamily": "monospace",
                    "letterSpacing": "3px"
                }
            ),

            # Título
            html.Div([
                html.H1(
                    "Salas de Reunião - o que está rolando hoje?",
                    style={
                        "textAlign": "center",
                        "marginTop": "15px",
                        "marginBottom": "5px", 
                        "color": "white",
                        "fontFamily": "'Orbitron', monospace"
                    }
                ),
            ]),

            # Container dos calendários
            html.Div([
                dcc.Interval(id="interval-component", interval=30*1000, n_intervals=0),

                html.Div(
                    id="salas-container",
                    style={
                        "display": "flex",
                        "flexWrap": "nowrap",
                        "marginTop": "15px",  # ❗ removido negativo
                        "overflowX": "auto",
                        "gap": "15px",
                        "padding": "15px 20px"
                    }
                ),
            ]),

        ], style={
            #"flex": "1",
            #"display": "flex",
            #"flexDirection": "column",
            #"overflow": "hidden"
            }),  

        #  FOOTER
        html.Footer([
    
            html.Div([
                html.Span("Equipe TechOps", style={"marginRight": "20px"}),
                html.Span("•", style={"marginRight": "20px"}),
                html.Span("2026", style={"marginRight": "20px"}),
                html.Span("•", style={"marginRight": "20px"}),
                html.Span("Versão 1.0", style={"marginRight": "20px"}),
            ])

        ],
            style={
                "width": "100%",
                "backgroundColor": "#151138" , 
                "color": "#aab0ff",
                "padding": "15px 20px",
                "fontSize": "12px",
                "borderTop": "1px solid rgba(255,255,255,0.1)",
                "display": "flex",
                "fontFamily": "monospace",
                "justifyContent": "center",
                "alignItems": "center",
                "letterSpacing": "0.5px"
            })

    ],
    style={
        "display": "flex",
        "flexDirection": "column",
        "height": "100vh",       
        "overflow": "hidden"     
    })