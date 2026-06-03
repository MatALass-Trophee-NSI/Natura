import pygame

BLANC = (240, 240, 240)
NOIR = (20, 20, 20)
GRIS = (60, 60, 70)
VERT = (15, 180, 25)
FOND = (25, 25, 30)

# Fenêtre fixe
SCREEN_W = 1366
SCREEN_H = 768


def police_auto(texte, rectangle, taille_max=100, facteur=0.45):
    for size in range(taille_max, 5, -1):
        font = pygame.font.Font(None, size)
        surf = font.render(texte, True, (255,255,255))
        w, h = surf.get_size()
        if w <= rectangle.w * 0.9 and h <= rectangle.h * facteur:
            return font
    return pygame.font.Font(None, 20)


class Bouton:
    def __init__(self, app, texte, x, y, w, h):
        self.app = app
        self.texte = texte
        self.x = int(x)
        self.y = int(y)
        self.w = int(w)
        self.h = int(h)
        self.hover = 0
        self.font = police_auto(texte, self.rect(), 60)

    def rect(self):
        return pygame.Rect(self.x, self.y, self.w, self.h)

    def draw(self, rect_override=None):
        rect = rect_override if rect_override else self.rect()
        curseur = pygame.mouse.get_pos()

        if rect.collidepoint(curseur):
            self.hover = min(1, self.hover+0.1)
        else:
            self.hover = max(0, self.hover-0.1)

        col_btn = (
            int(GRIS[0]+(VERT[0]-GRIS[0])*self.hover),
            int(GRIS[1]+(VERT[1]-GRIS[1])*self.hover),
            int(GRIS[2]+(VERT[2]-GRIS[2])*self.hover)
        )
        col_text = (
            int(VERT[0]-(VERT[0]-FOND[0])*self.hover),
            int(VERT[1]-(VERT[1]-FOND[1])*self.hover),
            int(VERT[2]-(VERT[2]-FOND[2])*self.hover)
        )

        pygame.draw.rect(self.app.fenetre, col_btn, rect, border_radius=20)
        t = self.font.render(self.texte, True, col_text)
        self.app.fenetre.blit(t, t.get_rect(center=rect.center))

    def clicked(self, event, rect_override=None):
        rect = rect_override if rect_override else self.rect()
        return event.type == pygame.MOUSEBUTTONDOWN and rect.collidepoint(event.pos)


class Slider:
    def __init__(self, app, valeur, x, y, w):
        self.app = app
        self.valeur = valeur
        self.drag = False
        self.x = int(x)
        self.y = int(y)
        self.w = int(w)
        self.h = 50
        self.font = police_auto(str(valeur)+'%', self.rect())

    def rect(self):
        return pygame.Rect(self.x, self.y, self.w, self.h)

    def traiter_event(self, event, rect_override=None):
        rect = rect_override if rect_override else self.rect()
        if event.type == pygame.MOUSEBUTTONDOWN and rect.collidepoint(event.pos):
            self.drag = True
        elif event.type == pygame.MOUSEBUTTONUP:
            self.drag = False
        elif event.type == pygame.MOUSEMOTION and self.drag:
            x = (event.pos[0] - rect.x) / rect.w
            self.valeur = max(0.0, min(1.0, x))


    def draw(self, rect_override=None):
        rect = rect_override if rect_override else self.rect()

        pygame.draw.rect(self.app.fenetre, GRIS, rect, border_radius=15)
        pygame.draw.rect(
            self.app.fenetre, VERT,
            (rect.x, rect.y, int(rect.w * self.valeur), rect.h),
            border_radius=15
        )

        t = self.font.render(str(int(self.valeur*100))+'%', True, VERT)
        self.app.fenetre.blit(t, t.get_rect(x=rect.right+15, centery=rect.centery))


class InputAction:
    def __init__(self, app, nom_action, key, x, y, w=200, h=40):
        self.app = app
        self.nom_action = nom_action
        self.key = key
        self.en_attente = False
        self.x = int(x)
        self.y = int(y)
        self.w = int(w)
        self.h = int(h)
        self.font = police_auto(pygame.key.name(self.key).upper(), self.rect(), 60)
        self.hover = 0

    def rect(self):
        return pygame.Rect(self.x, self.y, self.w, self.h)

    def draw(self, rect_override=None):
        rect = rect_override if rect_override else self.rect()
        curseur = pygame.mouse.get_pos()

        if rect.collidepoint(curseur):
            self.hover = min(1, self.hover+0.1)
        else:
            self.hover = max(0, self.hover-0.1)

        col_btn = (
            int(GRIS[0]+(VERT[0]-GRIS[0])*self.hover),
            int(GRIS[1]+(VERT[1]-GRIS[1])*self.hover),
            int(GRIS[2]+(VERT[2]-GRIS[2])*self.hover)
        )
        col_text = (
            int(VERT[0]-(VERT[0]-FOND[0])*self.hover),
            int(VERT[1]-(VERT[1]-FOND[1])*self.hover),
            int(VERT[2]-(VERT[2]-FOND[2])*self.hover)
        )

        pygame.draw.rect(self.app.fenetre, col_btn, rect, border_radius=10)

        txt = "Appuyez..." if self.en_attente else pygame.key.name(self.key).upper()
        t = self.font.render(txt, True, col_text)
        self.app.fenetre.blit(t, t.get_rect(center=rect.center))

    def traiter_event(self, event, rect_override=None):
        rect = rect_override if rect_override else self.rect()

        if self.en_attente:
            if event.type == pygame.KEYDOWN:
                self.key = event.key
                self.en_attente = False
                return True
            if event.type == pygame.MOUSEBUTTONDOWN and not rect.collidepoint(event.pos):
                self.en_attente = False
        else:
            if event.type == pygame.MOUSEBUTTONDOWN and rect.collidepoint(event.pos):
                self.en_attente = True
                return True
        return False


class Texte:
    def __init__(self, app, texte, x, y, w, h, taille_max=60, couleur=VERT):
        self.app = app
        self.texte = texte
        self.couleur = couleur
        self.x = int(x)
        self.y = int(y)
        self.w = int(w)
        self.h = int(h)
        self.font = police_auto(texte, self.rect(), taille_max)

    def rect(self):
        return pygame.Rect(self.x, self.y, self.w, self.h)

    def draw(self, rect_override=None):
        rect = rect_override if rect_override else self.rect()
        t = self.font.render(self.texte, True, self.couleur)
        self.app.fenetre.blit(t, t.get_rect(x=rect.left, centery=rect.centery))