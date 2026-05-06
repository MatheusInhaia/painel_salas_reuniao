from dash.dependencies import Input, Output
from core.salas_service import get_salas_events, SALA_CORES
from dash import html
import dash_fullcalendar as dfc
import pandas as pd
from config import SALAS
from datetime import datetime



def register_callbacks(app):
    
    @app.callback(
        Output("clock", "children"),
        Input("interval-component", "n_intervals")
    )
    def update_clock(n):
        now = datetime.now()

        hora = now.strftime("%H:%M")

        dias = [
            "Segunda-feira",
            "Terça-feira",
            "Quarta-feira",
            "Quinta-feira",
            "Sexta-feira",
            "Sábado",
            "Domingo"
        ]

        dia_semana = dias[now.weekday()]
        data = now.strftime("%d/%m")

        return html.Div([
            html.Div(
                hora,
                style={
                    "fontSize": "60px",
                    "fontWeight": "bold"
                }
            ),
            html.Div(
                f"{dia_semana} • {data}",
                style={
                    "fontSize": "22px",
                    "opacity": "0.9"
                }
            )
        ])
    @app.callback(
        Output("salas-container", "children"),
        Input("interval-component", "n_intervals")
    )
    def update_salas(n):
        df = get_salas_events()  # pega eventos reais
        salas_divs = []

        for sala in SALAS:
            eventos_sala = df[df["Sala"] == sala]
            events = []
            
            sala_nome_limpo = sala.split("@")[0].replace("501","").capitalize()

            for _, row in eventos_sala.iterrows():
                if pd.isna(row["Início Evento"]) or pd.isna(row["Fim Evento"]):
                    continue
                         
                cor_evento = row.get("Cor") or SALA_CORES.get(sala.lower(), "#999999")
                events.append({
                    "title": row["Próximo Evento"],
                    "start": row["Início Evento"].isoformat(),
                    "end": row["Fim Evento"].isoformat(),
                    "color": cor_evento
                })

            
            salas_divs.append(
                html.Div([
                    #html.H3(sala_nome_limpo, style={"color":"white", "textAlign":"center"}),
                    dfc.FullCalendar(
                        id=f"calendar-{sala}",
                        initialView='timeGridDay',
                        locale='pt-br',
                        headerToolbar={'start':'', 'center':'', 'end':''},
                        slotMinTime="08:00:00",
                        slotMaxTime="21:00:00",
                        slotDuration="00:30:00",
                        nowIndicator=True,
                        dayHeaderContent=sala_nome_limpo,
                        slotLabelInterval="00:30:00",
                        weekends=False,
                        slotLabelFormat={
                            "hour": "2-digit",
                            "minute": "2-digit",
                        },
                        events=events,
                        resources=[{"id": sala, "title": sala_nome_limpo}],
                        height=740,
                        style={
                            "backgroundColor":"white",
                            "borderRadius":"8px",
                            "boxShadow":"0 2px 8px rgba(0,0,0,0.15)",
                            "marginBottom":"5px",
                            "color":"white"
                        },
                        dayHeaderClassNames=["fc-bg-white"],
                        slotLabelClassNames=["fc-bg-white"],
                        eventColor="auto",
                    )
                ], style={
                    "flex":"0 0 250px",
                    "color":"white"})
            )

        return salas_divs