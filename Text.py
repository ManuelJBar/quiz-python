#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Quiz de consola (tipo test)
- Menú:
  1) Empezar cuestionario
  2) Ranking
  3) Salir
"""

import json
import os
import sys

QUESTIONS_FILE = "questions.json"
RANKINGS_FILE = "rankings.json"

# -----------------------------
# Cargar preguntas
# -----------------------------
def cargar_preguntas():
    default_questions = [
        {
            "pregunta": "¿Cuál es la capital de Francia?",
            "opciones": ["A. Madrid", "B. Roma", "C. París", "D. Berlín"],
            "respuesta_correcta": "C"
        },
        {
            "pregunta": "¿Cuál es el resultado de 9 x 7?",
            "opciones": ["A. 56", "B. 63", "C. 72", "D. 81"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Qué lenguaje ejecuta el navegador para páginas web?",
            "opciones": ["A. Python", "B. C++", "C. JavaScript", "D. Java"],
            "respuesta_correcta": "C"
        }
    ]
    if os.path.exists(QUESTIONS_FILE):
        try:
            with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return default_questions
    else:
        return default_questions

# -----------------------------
# Mostrar una pregunta
# -----------------------------
def mostrar_pregunta(pregunta, i, total):
    print("\n" + "-" * 60)
    print(f"Pregunta {i}/{total}")
    print(pregunta["pregunta"])
    for op in pregunta["opciones"]:
        print(f"  {op}")

# -----------------------------
# Obtener respuesta del usuario
# -----------------------------
def obtener_respuesta():
    while True:
        r = input("Tu respuesta (A/B/C/D): ").strip().upper()
        if r in ("A","B","C","D"):
            return r
        print("Entrada no válida. Prueba con A, B, C o D.")

# -----------------------------
# Mostrar resultados finales
# -----------------------------
def mostrar_resultados(nombre, aciertos, total):
    pct = (aciertos / total) * 100 if total else 0.0
    print("\n" + "=" * 60)
    print(f"Resultados para: {nombre}")
    print(f"Preguntas: {total}")
    print(f"Aciertos:  {aciertos}")
    print(f"Porcentaje: {pct:.1f}%")
    if pct >= 90:
        print("Valoración: ¡Excelente!")
    elif pct >= 75:
        print("Valoración: ¡Muy bien!")
    elif pct >= 60:
        print("Valoración: Bien, pero puedes mejorar.")
    elif pct >= 40:
        print("Valoración: Necesitas practicar.")
    else:
        print("Valoración: Toca repasar bastante.")
    print("=" * 60)

# -----------------------------
# Ranking
# -----------------------------
def guardar_en_ranking(nombre, aciertos, total):
    pct = (aciertos / total) * 100 if total else 0.0
    if os.path.exists(RANKINGS_FILE):
        with open(RANKINGS_FILE, "r", encoding="utf-8") as f:
            ranking = json.load(f)
    else:
        ranking = []
    ranking.append({"nombre": nombre, "aciertos": aciertos, "total": total, "porcentaje": round(pct,1)})
    ranking.sort(key=lambda r: (r["porcentaje"], r["aciertos"]), reverse=True)
    with open(RANKINGS_FILE, "w", encoding="utf-8") as f:
        json.dump(ranking, f, ensure_ascii=False, indent=2)

def mostrar_ranking():
    if not os.path.exists(RANKINGS_FILE):
        print("\n(No hay registros aún)")
        return
    with open(RANKINGS_FILE, "r", encoding="utf-8") as f:
        ranking = json.load(f)
    print("\n" + "=" * 60)
    print("RANKING (top 10):")
    print("-" * 60)
    for i, r in enumerate(ranking[:10], start=1):
        print(f"{i:>2}. {r['nombre']:<20}  {r['aciertos']:>2}/{r['total']:<2}  {r['porcentaje']:>5.1f}%")
    print("=" * 60)

# -----------------------------
# Lógica del cuestionario
# -----------------------------
def empezar_cuestionario():
    preguntas = cargar_preguntas()
    nombre = input("\nEscribe tu nombre (para ranking): ").strip()
    if not nombre:
        nombre = "Anónimo/a"
    total = len(preguntas)
    aciertos = 0
    for idx, p in enumerate(preguntas, start=1):
        mostrar_pregunta(p, idx, total)
        resp = obtener_respuesta()
        if resp == p["respuesta_correcta"]:
            aciertos += 1
            print("✅ ¡Correcto!")
        else:
            print(f"❌ Incorrecto. Respuesta correcta: {p['respuesta_correcta']}")
    mostrar_resultados(nombre, aciertos, total)
    guardar_en_ranking(nombre, aciertos, total)

# -----------------------------
# Menú principal
# -----------------------------
def menu():
    while True:
        print("\n" + "#" * 10 + " MENÚ " + "#" * 10)
        print("1 - Empezar cuestionario")
        print("2 - Ranking")
        print("3 - Salir")

        opcion = input("Elige una opción (1/2/3): ").strip()
        if opcion == "1":
            empezar_cuestionario()
        elif opcion == "2":
            mostrar_ranking()
        elif opcion == "3":
            print("¡Hasta la próxima!")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")

# -----------------------------
# Punto de entrada
# -----------------------------
if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        print("\n\nInterrumpido por el usuario. ¡Hasta luego!")
        sys.exit(0)
1