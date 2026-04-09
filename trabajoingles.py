import pygame
import random
import sys
import time

# ============================================================
#   SNAKE CON PREGUNTAS - Configuración del juego
# ============================================================

# ---------------------------------------------------------------
# 📝 EDITA LAS PREGUNTAS AQUÍ (líneas 19 a 80)
# Formato: {"pregunta": "...", "opciones": ["A", "B", "C", "D"], "respuesta": "A"}
# ---------------------------------------------------------------
PREGUNTAS = [
    {
        "pregunta": "How many years ago did the Halloween tradition begin?",
        "opciones": ["A) 500 years", "B) 1000 years", "C) More than 2000 years", "D) 3000 years"],
        "respuesta": "C"
    },
    {
        "pregunta": "What did the Celts believe happened on October 31st?",
        "opciones": ["A) Summer ended", "B) Monsters appeared", "C) The boundary between the living and the dead disappeared", "D) Winter began"],
        "respuesta": "C"
    },
    {
        "pregunta": "What did the Celts use to protect themselves from spirits?",
        "opciones": ["A) Candles", "B) Animal skins as disguises", "C) Gold masks", "D) Magic amulets"],
        "respuesta": "B"
    },
    {
        "pregunta": "In which country did people start using pumpkins for Jack-o'-lanterns?",
        "opciones": ["A) Ireland", "B) England", "C) United States", "D) Canada"],
        "respuesta": "C"
    },
    {
        "pregunta": "What was originally used in Ireland to make Jack-o'-lanterns?",
        "opciones": ["A) Potatoes", "B) Turnips", "C) Carrots", "D) Beets"],
        "respuesta": "B"
    },
    {
        "pregunta": "What do lit pumpkins indicate?",
        "opciones": ["A) The house is empty", "B) There is a party", "C) The house is ready for Trick or Treat", "D) It is dangerous to enter"],
        "respuesta": "C"
    },
    {
        "pregunta": "When did Halloween traditions arrive in the United States?",
        "opciones": ["A) 1700", "B) 1800", "C) In the 1840s", "D) 1900"],
        "respuesta": "C"
    },
    {
        "pregunta": "What do people usually decorate during Halloween?",
        "opciones": ["A) Schools", "B) Gardens and houses", "C) Only stores", "D) Churches"],
        "respuesta": "B"
    },
    {
        "pregunta": "Who popularized the most famous Halloween dance choreography?",
        "opciones": ["A) Elvis Presley", "B) Michael Jackson", "C) Madonna", "D) Prince"],
        "respuesta": "B"
    },
    {
        "pregunta": "Which song is considered the Halloween anthem?",
        "opciones": ["A) Ghostbusters", "B) Thriller", "C) Monster Mash", "D) Halloween Theme"],
        "respuesta": "B"
    },
]
# ---------------------------------------------------------------
# 📝 FIN DE LA SECCIÓN DE PREGUNTAS (línea 81)
# ---------------------------------------------------------------

# Configuración de la ventana
ANCHO = 900
ALTO = 700
CELDA = 20
COLS = ANCHO // CELDA
FILAS = (ALTO - 60) // CELDA

# Colores
NEGRO      = (10, 10, 15)
VERDE_OSC  = (0, 180, 80)
VERDE_CLAR = (50, 220, 120)
ROJO       = (220, 60, 60)
BLANCO     = (240, 240, 240)
GRIS       = (60, 60, 70)
AMARILLO   = (255, 220, 50)
AZUL_OSC   = (20, 30, 60)
AZUL_CLAR  = (80, 130, 220)
CYAN       = (0, 220, 200)
NARANJA    = (255, 140, 0)

FPS = 10

pygame.init()
pygame.display.set_caption("🐍 Snake Trivia")
pantalla = pygame.display.set_mode((ANCHO, ALTO))
reloj   = pygame.time.Clock()

fuente_grande  = pygame.font.SysFont("consolas", 28, bold=True)
fuente_media   = pygame.font.SysFont("consolas", 18, bold=True)
fuente_pequena = pygame.font.SysFont("consolas", 14)

# ──────────────────────────────────────────────
#  HELPERS
# ──────────────────────────────────────────────
def celda_a_pixel(col, fila):
    return col * CELDA, fila * CELDA + 60


def dibujar_texto_centrado(surface, texto, fuente, color, y):
    img = fuente.render(texto, True, color)
    x = (ANCHO - img.get_width()) // 2
    surface.blit(img, (x, y))


def dibujar_texto(surface, texto, fuente, color, x, y):
    img = fuente.render(texto, True, color)
    surface.blit(img, (x, y))


def nueva_comida(serpiente):
    while True:
        pos = (random.randint(0, COLS - 1), random.randint(0, FILAS - 1))
        if pos not in serpiente:
            return pos

# ──────────────────────────────────────────────
#  PANTALLA DE PREGUNTA
# ──────────────────────────────────────────────
def mostrar_pregunta(pregunta_data):
    respondido = False
    correcto   = False
    seleccion  = None
    mostrar_resultado = False
    t_resultado = 0

    while True:
        pantalla.fill(AZUL_OSC)

        pygame.draw.rect(pantalla, CYAN, (10, 10, ANCHO - 20, ALTO - 20), 2, border_radius=8)

        dibujar_texto_centrado(pantalla, "⚡ TRIVIA QUESTION ⚡", fuente_grande, CYAN, 30)
        pygame.draw.line(pantalla, GRIS, (30, 70), (ANCHO - 30, 70), 1)

        pregunta = pregunta_data["pregunta"]
        palabras = pregunta.split()
        lineas, linea = [], ""
        for p in palabras:
            if fuente_media.size(linea + p)[0] < ANCHO - 60:
                linea += p + " "
            else:
                lineas.append(linea.strip())
                linea = p + " "
        lineas.append(linea.strip())

        y_q = 90
        for l in lineas:
            dibujar_texto_centrado(pantalla, l, fuente_media, BLANCO, y_q)
            y_q += 28

        opciones = pregunta_data["opciones"]
        colores_op = [BLANCO] * 4
        if mostrar_resultado:
            for i, op in enumerate(opciones):
                letra = op[0]
                if letra == pregunta_data["respuesta"]:
                    colores_op[i] = VERDE_CLAR
                elif letra == seleccion:
                    colores_op[i] = ROJO

        y_op = y_q + 20
        for i, op in enumerate(opciones):
            dibujar_texto_centrado(pantalla, op, fuente_media, colores_op[i], y_op + i * 40)

        if not mostrar_resultado:
            dibujar_texto_centrado(pantalla, "Press A / B / C / D", fuente_pequena, GRIS, ALTO - 50)
        else:
            msg = "✅ CORRECT!" if correcto else f"❌ Wrong. Correct answer: {pregunta_data['respuesta']}"
            color_msg = VERDE_CLAR if correcto else ROJO
            dibujar_texto_centrado(pantalla, msg, fuente_grande, color_msg, ALTO - 60)
            dibujar_texto_centrado(pantalla, "Continuing in 2 seconds...", fuente_pequena, GRIS, ALTO - 30)

        pygame.display.flip()

        if mostrar_resultado and time.time() - t_resultado > 2:
            return correcto

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if evento.type == pygame.KEYDOWN and not mostrar_resultado:
                tecla = {pygame.K_a: "A", pygame.K_b: "B",
                         pygame.K_c: "C", pygame.K_d: "D"}.get(evento.key)
                if tecla:
                    seleccion = tecla
                    correcto  = (tecla == pregunta_data["respuesta"])
                    mostrar_resultado = True
                    t_resultado = time.time()

        reloj.tick(30)

# ──────────────────────────────────────────────
#  PANTALLA DE INICIO
# ──────────────────────────────────────────────
def pantalla_inicio():
    while True:
        pantalla.fill(NEGRO)
        t = pygame.time.get_ticks() / 1000
        c = int(abs((t % 2) - 1) * 100 + 50)
        dibujar_texto_centrado(pantalla, "SNAKE  TRIVIA", fuente_grande, (0, min(c + 80, 255), min(c, 255)), 120)
        dibujar_texto_centrado(pantalla, "Collect food and answer questions", fuente_pequena, GRIS, 180)
        dibujar_texto_centrado(pantalla, "Every 5 points = Trivia question", fuente_pequena, AMARILLO, 210)
        dibujar_texto_centrado(pantalla, "Arrow keys to move   |   ESC to exit", fuente_pequena, GRIS, 250)
        pygame.draw.rect(pantalla, VERDE_OSC, (ANCHO//2 - 80, 300, 160, 44), border_radius=8)
        dibujar_texto_centrado(pantalla, "PRESS ENTER", fuente_media, BLANCO, 311)
        pygame.display.flip()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    return
                if evento.key == pygame.K_ESCAPE:
                    pygame.quit(); sys.exit()
        reloj.tick(30)

# ──────────────────────────────────────────────
#  GAME OVER
# ──────────────────────────────────────────────
def pantalla_game_over(puntaje):
    while True:
        pantalla.fill(NEGRO)
        dibujar_texto_centrado(pantalla, "GAME  OVER", fuente_grande, ROJO, 140)
        dibujar_texto_centrado(pantalla, f"Final Score: {puntaje}", fuente_media, BLANCO, 200)
        dibujar_texto_centrado(pantalla, "ENTER = Restart   |   ESC = Exit", fuente_pequena, GRIS, 280)
        pygame.display.flip()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    return True
                if evento.key == pygame.K_ESCAPE:
                    pygame.quit(); sys.exit()
        reloj.tick(30)

# ──────────────────────────────────────────────
#  JUEGO PRINCIPAL
# ──────────────────────────────────────────────
def jugar():
    serpiente  = [(COLS // 2, FILAS // 2)]
    direccion  = (1, 0)
    siguiente  = direccion
    comida     = nueva_comida(serpiente)
    puntaje    = 0
    umbral     = 5
    preguntas_usadas = []

    def obtener_pregunta_random():
        disponibles = [p for p in PREGUNTAS if p not in preguntas_usadas]
        if not disponibles:
            preguntas_usadas.clear()
            disponibles = PREGUNTAS[:]
        pregunta = random.choice(disponibles)
        preguntas_usadas.append(pregunta)
        return pregunta

    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    pygame.quit(); sys.exit()
                if evento.key == pygame.K_UP    and direccion != (0, 1):  siguiente = (0, -1)
                if evento.key == pygame.K_DOWN  and direccion != (0,-1):  siguiente = (0,  1)
                if evento.key == pygame.K_LEFT  and direccion != (1, 0):  siguiente = (-1, 0)
                if evento.key == pygame.K_RIGHT and direccion != (-1,0):  siguiente = (1,  0)

        direccion = siguiente
        cabeza    = (serpiente[0][0] + direccion[0],
                     serpiente[0][1] + direccion[1])

        if (cabeza[0] < 0 or cabeza[0] >= COLS or
            cabeza[1] < 0 or cabeza[1] >= FILAS or
            cabeza in serpiente):
            return puntaje

        serpiente.insert(0, cabeza)

        if cabeza == comida:
            puntaje += 1
            comida = nueva_comida(serpiente)

            if puntaje >= umbral:
                umbral += 5
                pregunta = obtener_pregunta_random()
                acerto   = mostrar_pregunta(pregunta)
                if not acerto:
                    for _ in range(min(3, len(serpiente) - 1)):
                        serpiente.pop()
        else:
            serpiente.pop()

        pantalla.fill(NEGRO)

        pygame.draw.rect(pantalla, AZUL_OSC, (0, 0, ANCHO, 55))
        pygame.draw.line(pantalla, CYAN, (0, 55), (ANCHO, 55), 1)
        dibujar_texto(pantalla, f"🍎 Score: {puntaje}", fuente_media, VERDE_CLAR, 10, 14)
        dibujar_texto(pantalla, f"❓ Next question in: {umbral - puntaje} pts", fuente_pequena, AMARILLO, ANCHO - 260, 20)

        for col in range(COLS):
            for fila in range(FILAS):
                r = pygame.Rect(celda_a_pixel(col, fila), (CELDA - 1, CELDA - 1))
                pygame.draw.rect(pantalla, (18, 18, 25), r)

        cx, cy = celda_a_pixel(comida[0], comida[1])
        pygame.draw.ellipse(pantalla, ROJO, (cx + 2, cy + 2, CELDA - 4, CELDA - 4))
        pygame.draw.ellipse(pantalla, (255, 120, 120), (cx + 4, cy + 4, 6, 6))

        for i, seg in enumerate(serpiente):
            sx, sy = celda_a_pixel(seg[0], seg[1])
            color  = VERDE_CLAR if i == 0 else VERDE_OSC
            r      = pygame.Rect(sx + 1, sy + 1, CELDA - 2, CELDA - 2)
            pygame.draw.rect(pantalla, color, r, border_radius=4)

        pygame.display.flip()
        reloj.tick(FPS)

# ──────────────────────────────────────────────
#  MAIN
# ──────────────────────────────────────────────
if __name__ == "__main__":
    pantalla_inicio()
    while True:
        puntaje = jugar()
        if not pantalla_game_over(puntaje):
            break