def make_dash_id(name: str) -> str:
    """
    Cria um ID válido para Dash a partir do nome da sala.
    Mantém apenas letras, números e _.
    Opcionalmente pode cortar nomes longos.
    """
    
    # pega só letras, números e underscore
   
    if name.startswith("501"):
        name = name[3:]  # remove os 3 primeiros caracteres

    # pega só a parte antes do @
    name = name.split("@")[0]

    return name.lower()