# app.py
from flask import Flask, render_template, request
from perception import extraer_datos_equipo

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    dictamen = None
    hechos = None
    equipo_seleccionado = []
    habilidades_seleccionadas = []
    matriz_tipos = None
    pokemon_data = None

    if request.method == "POST":
        # Capturar Pokémon y sus Habilidades
        equipo_seleccionado = [request.form.get(f"poke{i}") for i in range(1, 7)]
        habilidades_seleccionadas = [request.form.get(f"ability{i}") for i in range(1, 7)]
        
        # Enviamos ambas listas al módulo de percepción
        resultado_percepcion = extraer_datos_equipo(equipo_seleccionado, habilidades_seleccionadas)
        
        if resultado_percepcion:
            hechos = resultado_percepcion["hechos"]
            matriz_tipos = resultado_percepcion["matriz"]
            pokemon_data = resultado_percepcion["pokemon_data"]
            
            D, C, S, R = hechos["D"], hechos["C"], hechos["S"], hechos["R"]
            
            # Veredictos de la Inteligencia Artificial
            if D or (not S):
                dictamen = {
                    "estado": "DESEQUILIBRADO",
                    "clase": "danger",
                    "motivo": "Tu equipo comparte demasiadas debilidades elementales críticas o sus estadísticas base son muy bajas para el entorno competitivo."
                }
            elif (not D) and C and S and R:
                dictamen = {
                    "estado": "COMPETITIVO",
                    "clase": "success",
                    "motivo": "¡Excelente sinergia! Las habilidades e inmunidades cubren las debilidades del equipo de manera óptima."
                }
            elif (not D) and S and R and (not C):
                dictamen = {
                    "estado": "EQUILIBRADO",
                    "clase": "warning",
                    "motivo": "La composición y sus habilidades son defensivamente sólidas, pero carece de cobertura de tipos para presionar ofensivamente."
                }
            else:
                dictamen = {
                    "estado": "INDETERMINADO",
                    "clase": "secondary",
                    "motivo": "Los datos recopilados no son conclusivos para las reglas actuales."
                }

    return render_template(
        "index.html", 
        dictamen=dictamen, 
        hechos=hechos, 
        equipo=equipo_seleccionado,
        habilidades_seleccionadas=habilidades_seleccionadas,
        matriz=matriz_tipos, 
        pokes=pokemon_data
    )

if __name__ == "__main__":
    app.run(debug=True, port=5000)