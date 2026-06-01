# perception.py
import requests

TABLA_MAESTRA_TIPOS = {
    "normal": {"rock": 0.5, "ghost": 0.0, "steel": 0.5},
    "fire": {"fire": 0.5, "water": 0.5, "grass": 2.0, "ice": 2.0, "bug": 2.0, "rock": 0.5, "dragon": 0.5, "steel": 2.0},
    "water": {"fire": 2.0, "water": 0.5, "grass": 0.5, "ground": 2.0, "rock": 2.0, "dragon": 0.5},
    "electric": {"water": 2.0, "electric": 0.5, "grass": 0.5, "ground": 0.0, "flying": 2.0, "dragon": 0.5},
    "grass": {"fire": 0.5, "water": 2.0, "grass": 0.5, "poison": 0.5, "ground": 2.0, "flying": 0.5, "bug": 0.5, "rock": 2.0, "dragon": 0.5, "steel": 0.5},
    "ice": {"fire": 0.5, "water": 0.5, "grass": 2.0, "ice": 0.5, "ground": 2.0, "flying": 2.0, "dragon": 2.0, "steel": 0.5},
    "fighting": {"normal": 2.0, "ice": 2.0, "poison": 0.5, "flying": 0.5, "psychic": 0.5, "bug": 0.5, "rock": 2.0, "ghost": 0.0, "dark": 2.0, "steel": 2.0, "fairy": 0.5},
    "poison": {"grass": 2.0, "poison": 0.5, "ground": 0.5, "rock": 0.5, "ghost": 0.5, "steel": 0.0, "fairy": 2.0},
    "ground": {"fire": 2.0, "electric": 2.0, "grass": 0.5, "poison": 2.0, "flying": 0.0, "bug": 0.5, "rock": 2.0, "steel": 2.0},
    "flying": {"grass": 2.0, "electric": 0.5, "fighting": 2.0, "bug": 2.0, "rock": 0.5, "steel": 0.5},
    "psychic": {"fighting": 2.0, "poison": 2.0, "psychic": 0.5, "dark": 0.0, "steel": 0.5},
    "bug": {"fire": 0.5, "grass": 2.0, "fighting": 0.5, "poison": 0.5, "flying": 0.5, "psychic": 2.0, "ghost": 0.5, "dark": 2.0, "steel": 0.5, "fairy": 0.5},
    "rock": {"fire": 2.0, "ice": 2.0, "fighting": 0.5, "ground": 0.5, "flying": 2.0, "bug": 2.0, "steel": 0.5},
    "ghost": {"normal": 0.0, "psychic": 2.0, "ghost": 2.0, "dark": 0.5},
    "dragon": {"dragon": 2.0, "steel": 0.5, "fairy": 0.0},
    "dark": {"fighting": 0.5, "psychic": 2.0, "ghost": 2.0, "dark": 0.5, "fairy": 0.5},
    "steel": {"fire": 0.5, "water": 0.5, "electric": 0.5, "ice": 2.0, "rock": 2.0, "steel": 0.5, "fairy": 2.0},
    "fairy": {"fire": 0.5, "fighting": 2.0, "poison": 0.5, "dragon": 2.0, "dark": 2.0, "steel": 0.5}
}

TODOS_LOS_TIPOS = list(TABLA_MAESTRA_TIPOS.keys())

EFECTOS_HABILIDADES = {
    "levitate": {"ground": 0.0},
    "water-absorb": {"water": 0.0},
    "storm-drain": {"water": 0.0},
    "dry-skin": {"water": 0.0, "fire": 1.25},
    "volt-absorb": {"electric": 0.0},
    "motor-drive": {"electric": 0.0},
    "lightning-rod": {"electric": 0.0},
    "flash-fire": {"fire": 0.0},
    "well-baked-body": {"fire": 0.0},
    "sap-sipper": {"grass": 0.0},
    "earth-eater": {"ground": 0.0},
    "thick-fat": {"fire": 0.5, "ice": 0.5},
    "purifying-salt": {"ghost": 0.5}
}

def generar_matriz_debilidades(lista_pokemon_data):
    matriz = []
    for tipo_ataque in TODOS_LOS_TIPOS:
        fila = {
            "tipo_ataque": tipo_ataque,
            "multiplicadores": [],
            "total_debil": 0,
            "total_resist": 0
        }
        
        for data in lista_pokemon_data:
            if not data: continue
            
            mult_total = 1.0
            for tipo_defensor in data['tipos']:
                mult = TABLA_MAESTRA_TIPOS.get(tipo_ataque, {}).get(tipo_defensor, 1.0)
                mult_total *= mult
                
            hab = data.get("habilidad")
            if hab in EFECTOS_HABILIDADES and tipo_ataque in EFECTOS_HABILIDADES[hab]:
                efecto = EFECTOS_HABILIDADES[hab][tipo_ataque]
                if efecto == 0.0:
                    mult_total = 0.0 
                else:
                    mult_total *= efecto
                
            fila["multiplicadores"].append(mult_total)
            
            if mult_total > 1.0:
                fila["total_debil"] += 1
            elif mult_total < 1.0 and mult_total > 0:
                fila["total_resist"] += 1
            elif mult_total == 0:
                fila["total_resist"] += 1 
                
        matriz.append(fila)
    return matriz

def extraer_datos_equipo(lista_pokemon, lista_habilidades):
    bst_total_equipo = 0
    tiene_atacante_rapido = False
    tiene_defensivo_puro = False
    datos_completos = []
    
    for nombre, habilidad in zip(lista_pokemon, lista_habilidades):
        if not nombre or not nombre.strip():
            continue
            
        url = f"https://pokeapi.co/api/v2/pokemon/{nombre.lower().strip()}"
        response = requests.get(url)
        
        if response.status_code != 200:
            continue
            
        data = response.json()
        tipos_nombres = [t['type']['name'] for t in data['types']]
        
        # --- NUEVO: Extraer Nombre y Descripción en Español de la Habilidad ---
        habilidad_nombre_es = habilidad.capitalize().replace('-', ' ') if habilidad else ""
        habilidad_desc_es = "Descripción no disponible."
        
        if habilidad:
            try:
                res_hab = requests.get(f"https://pokeapi.co/api/v2/ability/{habilidad}")
                if res_hab.status_code == 200:
                    data_hab = res_hab.json()
                    
                    # Buscar nombre en español
                    for n in data_hab.get("names", []):
                        if n["language"]["name"] == "es":
                            habilidad_nombre_es = n["name"]
                            break
                    
                    # Buscar descripción en español (limpiando saltos de línea \n y \f)
                    for f in data_hab.get("flavor_text_entries", []):
                        if f["language"]["name"] == "es":
                            habilidad_desc_es = f["flavor_text"].replace("\n", " ").replace("\f", " ")
                            break
            except:
                pass
        
        datos_completos.append({
            "nombre": nombre,
            "sprite": data['sprites']['front_default'],
            "tipos": tipos_nombres,
            "habilidad": habilidad,
            "habilidad_nombre_es": habilidad_nombre_es,
            "habilidad_desc": habilidad_desc_es
        })
        
        bst_pokemon = sum([stat['base_stat'] for stat in data['stats']])
        bst_total_equipo += bst_pokemon
        
        velocidad = data['stats'][5]['base_stat']
        defensa = data['stats'][2]['base_stat']
        if velocidad > 100: tiene_atacante_rapido = True
        if defensa > 100: tiene_defensivo_puro = True

    if not datos_completos:
        return None

    matriz_tipos = generar_matriz_debilidades(datos_completos)
    
    debilidad_critica = any(fila["total_debil"] >= 3 for fila in matriz_tipos)
    estadisticas_altas = (bst_total_equipo / max(len(datos_completos), 1)) >= 480
    cobertura_ofensiva = True 
    roles_listos = tiene_atacante_rapido and tiene_defensivo_puro

    return {
        "hechos": {"D": debilidad_critica, "C": cobertura_ofensiva, "S": estadisticas_altas, "R": roles_listos},
        "matriz": matriz_tipos,
        "pokemon_data": datos_completos
    }