import pygame
import random
import sys

# Inicialização
pygame.init()

# Configurações da tela
LARGURA = 600
ALTURA = 400
TAMANHO = 20

TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Snake Game")

# Cores
PRETO = (0, 0, 0)
VERDE = (0, 255, 0)
VERMELHO = (255, 0, 0)
BRANCO = (255, 255, 255)

# Fonte
fonte = pygame.font.SysFont("Arial", 24)

# Clock
clock = pygame.time.Clock()
FPS = 10

# Cobra
snake = [(100, 100), (80, 100), (60, 100)]
direcao = (TAMANHO, 0)

# Pontuação
pontuacao = 0

# Comida
def gerar_comida():
    x = random.randrange(0, LARGURA, TAMANHO)
    y = random.randrange(0, ALTURA, TAMANHO)
    return (x, y)

comida = gerar_comida()

def desenhar():
    TELA.fill(PRETO)

    for parte in snake:
        pygame.draw.rect(TELA, VERDE, (*parte, TAMANHO, TAMANHO))

    pygame.draw.rect(TELA, VERMELHO, (*comida, TAMANHO, TAMANHO))

    # Mostrar pontuação
    texto = fonte.render(f"Pontuação: {pontuacao}", True, BRANCO)
    TELA.blit(texto, (10, 10))

    pygame.display.update()

def mover():
    global comida
    global pontuacao

    x, y = snake[0]
    dx, dy = direcao
    nova_cabeca = (x + dx, y + dy)

    # Colisão com parede ou corpo
    if (
        nova_cabeca[0] < 0 or nova_cabeca[0] >= LARGURA or
        nova_cabeca[1] < 0 or nova_cabeca[1] >= ALTURA or
        nova_cabeca in snake
    ):
        pygame.quit()
        sys.exit()

    snake.insert(0, nova_cabeca)

    if nova_cabeca == comida:
        comida = gerar_comida()
        pontuacao += 1
    else:
        snake.pop()

# Loop principal
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_w and direcao != (0, TAMANHO):
                direcao = (0, -TAMANHO)
            elif evento.key == pygame.K_s and direcao != (0, -TAMANHO):
                direcao = (0, TAMANHO)
            elif evento.key == pygame.K_a and direcao != (TAMANHO, 0):
                direcao = (-TAMANHO, 0)
            elif evento.key == pygame.K_d and direcao != (-TAMANHO, 0):
                direcao = (TAMANHO, 0)

    mover()
    desenhar()
    clock.tick(FPS)