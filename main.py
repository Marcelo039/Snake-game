import pygame
import random
import sys

pygame.init()

# Configurações
LARGURA = 600
ALTURA = 400
TAMANHO = 20

TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Snake Game")

# Cores
PRETO = (0, 0, 0)
VERDE = (0, 255, 0)
VERDE_ESCURO = (0, 200, 0)
VERMELHO = (255, 0, 0)
BRANCO = (255, 255, 255)

# Fonte
fonte = pygame.font.SysFont("Arial", 24)
fonte_grande = pygame.font.SysFont("Arial", 48)

clock = pygame.time.Clock()
FPS = 10

def gerar_comida(snake):
    while True:
        x = random.randrange(0, LARGURA, TAMANHO)
        y = random.randrange(0, ALTURA, TAMANHO)
        comida = (x, y)
        if comida not in snake:
            return comida

def reiniciar_jogo():
    snake = [(100, 100), (80, 100), (60, 100)]
    direcao = (TAMANHO, 0)
    pontuacao = 0
    comida = gerar_comida(snake)
    estado = "jogando"
    return snake, direcao, pontuacao, comida, estado

snake, direcao, pontuacao, comida, estado = reiniciar_jogo()

def desenhar():
    TELA.fill(PRETO)

    if estado == "jogando":
        for i, parte in enumerate(snake):
            cor = VERDE_ESCURO if i == 0 else VERDE
            pygame.draw.rect(TELA, cor, (*parte, TAMANHO, TAMANHO))

        pygame.draw.rect(TELA, VERMELHO, (*comida, TAMANHO, TAMANHO))

        texto = fonte.render(f"Pontuação: {pontuacao}", True, BRANCO)
        TELA.blit(texto, (10, 10))

    elif estado == "game_over":
        texto_game_over = fonte_grande.render("GAME OVER", True, VERMELHO)
        texto_pontos = fonte.render(f"Pontuação: {pontuacao}", True, BRANCO)
        texto_reiniciar = fonte.render("Pressione R para Reiniciar", True, BRANCO)
        texto_sair = fonte.render("Pressione Q para Sair", True, BRANCO)

        TELA.blit(texto_game_over, (LARGURA//2 - 140, ALTURA//2 - 80))
        TELA.blit(texto_pontos, (LARGURA//2 - 70, ALTURA//2 - 20))
        TELA.blit(texto_reiniciar, (LARGURA//2 - 140, ALTURA//2 + 20))
        TELA.blit(texto_sair, (LARGURA//2 - 110, ALTURA//2 + 50))

    pygame.display.update()

def mover():
    global pontuacao, estado

    x, y = snake[0]
    dx, dy = direcao
    nova_cabeca = (x + dx, y + dy)

    # Colisão
    if (
        nova_cabeca[0] < 0 or nova_cabeca[0] >= LARGURA or
        nova_cabeca[1] < 0 or nova_cabeca[1] >= ALTURA or
        nova_cabeca in snake
    ):
        estado = "game_over"
        return

    snake.insert(0, nova_cabeca)

    if nova_cabeca == comida:
        pontuacao += 1
        comida_pos = gerar_comida(snake)
        globals()["comida"] = comida_pos
    else:
        snake.pop()

# Loop principal
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if evento.type == pygame.KEYDOWN:
            if estado == "jogando":
                if evento.key == pygame.K_w and direcao != (0, TAMANHO):
                    direcao = (0, -TAMANHO)
                elif evento.key == pygame.K_s and direcao != (0, -TAMANHO):
                    direcao = (0, TAMANHO)
                elif evento.key == pygame.K_a and direcao != (TAMANHO, 0):
                    direcao = (-TAMANHO, 0)
                elif evento.key == pygame.K_d and direcao != (-TAMANHO, 0):
                    direcao = (TAMANHO, 0)

            elif estado == "game_over":
                if evento.key == pygame.K_r:
                    snake, direcao, pontuacao, comida, estado = reiniciar_jogo()
                elif evento.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

    if estado == "jogando":
        mover()

    desenhar()
    clock.tick(FPS)