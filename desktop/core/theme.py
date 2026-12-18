"""Color palette and drawing helpers shared by every desktop window."""
import pygame

# Warm Paper & Sage palette
W, H = 1280, 982
FPS = 60

BG_PAGE = (237, 232, 223)
CARD_BG = (250, 248, 244)
SURFACE_SOFT = (241, 237, 228)
SURFACE_ARENA = (230, 224, 212)
BORDER = (220, 213, 201)
BORDER_DARK = (197, 189, 176)

TEXT_MAIN = (36, 34, 31)
TEXT_MUTED = (107, 101, 92)

PRIMARY = (67, 56, 202)
PRIMARY_SOFT = (232, 230, 248)

DFS_ACCENT = (194, 65, 12)
DFS_SOFT = (250, 232, 223)

UCS_ACCENT = (15, 118, 110)
UCS_SOFT = (222, 245, 242)

DLS_ACCENT = (126, 34, 206)
DLS_SOFT = (243, 232, 255)

IDS_ACCENT = (2, 132, 199)
IDS_SOFT = (224, 242, 254)

GREEDY_ACCENT = (180, 83, 9)
GREEDY_SOFT = (254, 243, 199)

ASTAR_ACCENT = (5, 150, 105)
ASTAR_SOFT = (209, 250, 229)

RBFS_ACCENT = (190, 24, 93)
RBFS_SOFT = (252, 231, 243)

HC_ACCENT = (51, 65, 85)
HC_SOFT = (226, 232, 240)

SA_ACCENT = (77, 124, 15)
SA_SOFT = (236, 252, 203)

CLEAN_BG = (230, 242, 234)
CLEAN_BORDER = (159, 209, 175)
CLEAN_TEXT = (28, 94, 55)

DIRTY_BG = (248, 234, 216)
DIRTY_BORDER = (229, 184, 135)
DIRTY_TEXT = (154, 52, 18)

TILE_BG = (255, 253, 249)
TILE_LIP = (207, 199, 184)
TILE_LOCKED_BG = (223, 240, 228)
TILE_LOCKED_LIP = (149, 201, 166)
TILE_MOVED_BG = (236, 234, 250)
TILE_MOVED_BORDER = (129, 140, 248)


def draw_rounded_rect(surf, rect, color, radius=12, border_color=None, border_width=1):
    pygame.draw.rect(surf, color, rect, border_radius=radius)
    if border_color is not None and border_width > 0:
        pygame.draw.rect(surf, border_color, rect, width=border_width, border_radius=radius)


def draw_button(surf, rect, text, font, bg, fg, border=None, hover=False, radius=8):
    col = tuple(max(0, min(255, c - 10)) for c in bg) if hover else bg
    draw_rounded_rect(surf, rect, col, radius=radius, border_color=border, border_width=1 if border else 0)
    lbl = font.render(text, True, fg)
    surf.blit(lbl, lbl.get_rect(center=rect.center))
