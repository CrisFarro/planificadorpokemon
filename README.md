# 🤖 PokéAgent IA - Evaluador de Equipos Poke

Un Sistema Experto basado en **Lógica Proposicional** que evalúa la viabilidad competitiva de un equipo Pokémon en tiempo real. 

🌍 **¡Pruébalo en vivo aquí!:** [Tu enlace de Render aquí]

## 🛠️ ¿Cómo funciona?
Este agente inteligente utiliza *Forward Chaining* (Encadenamiento hacia adelante) para analizar:
* **Debilidades críticas:** Calcula una matriz de tipos y detecta vulnerabilidades compartidas.
* **Estadísticas Base (BST):** Asegura que el equipo tenga un nivel competitivo.
* **Roles Estratégicos:** Identifica la sinergia entre atacantes y defensores.
* **Habilidades Especiales:** Toma en cuenta inmunidades (ej. Levitación, Absorbe Fuego) traduciéndolas de la PokéAPI.

## 🚀 Tecnologías utilizadas
* **Backend:** Python + Flask
* **Frontend:** HTML5, Bootstrap 5, JavaScript
* **Motor Lógico:** Lógica Proposicional Simbólica
* **Datos:** PokéAPI