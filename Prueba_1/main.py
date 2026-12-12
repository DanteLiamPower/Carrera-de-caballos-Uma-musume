import pygame
import random
import sys
import math
# ahora con un entorno virtual y tambien un requerimiento.txt
# --- Configuración Visual ---
WIDTH, HEIGHT = 1000, 650
FPS = 60
META_X = WIDTH - 100

# Paleta de Colores
SKY_BLUE = (135, 206, 250)
UI_BG = (40, 44, 52)
GOLD = (255, 215, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)         # Corregido: Definición de color negro
GREEN_TRACK = (50, 160, 80)
DIRT_ROAD = (150, 100, 50)
UI_ACCENT = (255, 105, 180) # Rosa fuerte para narración

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Umamusume Racing: Horse Spirits")
clock = pygame.time.Clock()

# Fuentes
font_large = pygame.font.SysFont("Impact", 42)
font_med = pygame.font.SysFont("Verdana", 22, bold=True)
font_small = pygame.font.SysFont("Verdana", 16, bold=True)
font_narrador = pygame.font.SysFont("Courier New", 24, bold=True)

# --- Datos de las Corredoras ---
DATOS_UMAS = [
    {"nombre": "Special Week", "color": (255, 80, 80), "vel": 4.6, "accel": 0.18, "desc": "Equilibrada"},
    {"nombre": "Silence Suzuka", "color": (50, 255, 150), "vel": 5.4, "accel": 0.09, "desc": "Velocidad Extrema"},
    {"nombre": "Tokai Teio", "color": (80, 150, 255), "vel": 4.8, "accel": 0.22, "desc": "Arranque Explosivo"},
    {"nombre": "Gold Ship", "color": (200, 200, 200), "vel": 5.8, "accel": 0.06, "desc": "Rematadora Final"},
    {"nombre": "Mejiro McQueen", "color": (200, 150, 255), "vel": 4.7, "accel": 0.16, "desc": "Resistencia Pura"}
]

class HorseSprite:
    def __init__(self, index, datos, y_pos):
        self.nombre = datos["nombre"]
        self.color = datos["color"]
        self.vel_max = datos["vel"]
        self.accel = datos["accel"]
        self.x = 50
        self.y = y_pos
        self.velocidad = 0
        self.frame = random.uniform(0, 5) # Desfase para que no todos salten igual
        self.termino = False
        self.skill_activa = False

    def mover(self):
        if not self.termino:
            # Lógica de aceleración progresiva
            if self.velocidad < self.vel_max:
                self.velocidad += self.accel
            
            # Evento Aleatorio: Burst de energía (Skill)
            if self.x > WIDTH * 0.4 and random.random() < 0.006 and not self.skill_activa:
                self.skill_activa = True
            
            extra = 2.0 if self.skill_activa else 0
            self.x += self.velocidad + extra + random.uniform(-0.3, 0.3)
            self.frame += 0.25 
            
            if self.x >= META_X:
                self.x = META_X
                self.termino = True

    def dibujar(self, superficie):
        x, y = self.x, self.y
        jump = abs(math.sin(self.frame) * 10)
        leg_move = math.sin(self.frame) * 15
        
        # Aura de Skill
        if self.skill_activa:
            pygame.draw.ellipse(superficie, GOLD, (x-15, y-15-jump, 100, 60), 3)

        # 1. Patas
        pygame.draw.line(superficie, BLACK, (x+15, y+25-jump), (x+10-leg_move, y+45), 4)
        pygame.draw.line(superficie, BLACK, (x+45, y+25-jump), (x+40+leg_move, y+45), 4)
        
        # 2. Cola
        pygame.draw.polygon(superficie, self.color, [(x, y+10-jump), (x-20, y-5-jump), (x-15, y+20-jump)])

        # 3. Cuerpo
        pygame.draw.ellipse(superficie, self.color, (x, y-jump, 70, 40))
        pygame.draw.ellipse(superficie, WHITE, (x+10, y+5-jump, 50, 15), 1)
        
        # 4. Cuello y Cabeza
        pygame.draw.polygon(superficie, self.color, [(x+50, y+10-jump), (x+75, y-20-jump), (x+90, y-10-jump), (x+65, y+30-jump)])
        pygame.draw.ellipse(superficie, self.color, (x+75, y-25-jump, 30, 20)) # Cabeza
        
        # 5. Orejas y Ojo
        pygame.draw.circle(superficie, self.color, (int(x+80), int(y-28-jump)), 6)
        pygame.draw.circle(superficie, BLACK, (int(x+95), int(y-18-jump)), 3)

        # Etiqueta de Nombre
        n_surf = font_small.render(self.nombre, True, WHITE)
        superficie.blit(n_surf, (x, y + 50))

def dibujar_menu(saldo):
    seleccion = None
    while seleccion is None:
        screen.fill(UI_BG)
        header = font_large.render("UMAMUSUME DERBY", True, GOLD)
        screen.blit(header, (WIDTH//2 - header.get_width()//2, 30))
        
        sub = font_small.render(f"SALDO DISPONIBLE: ${saldo}  |  APUESTA: $100", True, WHITE)
        screen.blit(sub, (WIDTH//2 - sub.get_width()//2, 90))

        botones = []
        for i, data in enumerate(DATOS_UMAS):
            rect = pygame.Rect(100, 140 + (i * 90), 800, 75)
            color_btn = (60, 64, 72)
            if rect.collidepoint(pygame.mouse.get_pos()):
                color_btn = (90, 95, 110)
            
            pygame.draw.rect(screen, color_btn, rect, border_radius=12)
            pygame.draw.rect(screen, data["color"], (rect.x, rect.y, 15, 75), border_radius=12)
            
            n_txt = font_med.render(data["nombre"], True, WHITE)
            d_txt = font_small.render(data["desc"], True, (180, 180, 180))
            screen.blit(n_txt, (rect.x + 35, rect.y + 12))
            screen.blit(d_txt, (rect.x + 35, rect.y + 42))
            
            # Barras de Stats
            stat_w = data["vel"] * 25
            pygame.draw.rect(screen, BLACK, (rect.x + 550, rect.y + 35, 150, 12), border_radius=5)
            pygame.draw.rect(screen, GOLD, (rect.x + 550, rect.y + 35, stat_w, 12), border_radius=5)
            v_txt = font_small.render("POTENCIAL DE LA POTRA", True, GOLD)
            screen.blit(v_txt, (rect.x + 550, rect.y + 12))
            
            botones.append((rect, i))

        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                for rect, idx in botones:
                    if rect.collidepoint(event.pos): seleccion = idx

        pygame.display.flip()
        clock.tick(FPS)
    return seleccion

# --- Lógica de Carrera ---
saldo = 1000
while True:
    idx_apuesta = dibujar_menu(saldo)
    saldo -= 100
    nombre_apuesta = DATOS_UMAS[idx_apuesta]["nombre"]
    
    corredores = [HorseSprite(i, DATOS_UMAS[i], 160 + (i * 90)) for i in range(5)]
    corriendo = True
    ganador = None
    comentario = "¡Se abren las puertas! ¡Comienza la carrera!"

    while corriendo:
        screen.fill(GREEN_TRACK)
        pygame.draw.rect(screen, DIRT_ROAD, (0, 130, WIDTH, 450))
        
        # Carriles y Meta
        for i in range(6):
            pygame.draw.line(screen, WHITE, (0, 130 + i*90), (WIDTH, 130 + i*90), 2)
        for m in range(0, 450, 25):
            c_meta = WHITE if (m // 25) % 2 == 0 else BLACK
            pygame.draw.rect(screen, c_meta, (META_X, 130 + m, 35, 25))

        # --- Sistema de Narración ---
        lider = max(corredores, key=lambda h: h.x)
        if not lider.termino:
            if lider.skill_activa:
                comentario = f"¡INCREÍBLE! ¡{lider.nombre} activa su habilidad y vuela!"
            else:
                comentario = f"¡{lider.nombre} va en cabeza!"
        else:
            comentario = f"¡Tenemos una ganadora: {ganador}!"

        # Dibujar Narración
        n_box = pygame.Rect(0, 0, WIDTH, 60)
        pygame.draw.rect(screen, BLACK, n_box)
        pygame.draw.line(screen, GOLD, (0, 60), (WIDTH, 60), 3)
        txt_nar = font_narrador.render(comentario.upper(), True, UI_ACCENT)
        screen.blit(txt_nar, (WIDTH//2 - txt_nar.get_width()//2, 15))

        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()

        for h in corredores:
            h.mover()
            h.dibujar(screen)
            if h.termino and ganador is None:
                ganador = h.nombre
        
        if all(h.termino for h in corredores): corriendo = False

        pygame.display.flip()
        clock.tick(FPS)

    # --- Resultado Final ---
    if ganador == nombre_apuesta:
        pago = 400
        saldo += pago
        msg = f"¡VICTORIA PARA {ganador.upper()}! Recibes ${pago}"
    else:
        msg = f"DERROTA. {ganador} ganó. Perdiste tu apuesta."

    final = True
    while final:
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        screen.blit(overlay, (0,0))
        
        res_surf = font_large.render(msg, True, GOLD)
        screen.blit(res_surf, (WIDTH//2 - res_surf.get_width()//2, HEIGHT//2 - 40))
        cont_surf = font_med.render("PRESIONA ESPACIO PARA VOLVER AL PADDOCK", True, WHITE)
        screen.blit(cont_surf, (WIDTH//2 - cont_surf.get_width()//2, HEIGHT//2 + 40))
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                final = False
        pygame.display.flip()