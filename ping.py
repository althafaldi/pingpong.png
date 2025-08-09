import pygame
pygame.init()

lebar_scene = 500
tinggi_scene = 500
judul_scene = 'ping pong'
gambar_latar = 'kayu.png'
GAME_ON = True
GAME_OVER = False

SCENE = pygame.display.set_mode((lebar_scene, tinggi_scene))
pygame.display.set_caption(judul_scene)
LATAR = pygame.transform.scale(pygame.image.load(gambar_latar), (lebar_scene, tinggi_scene))

class GameSprite(pygame.sprite.Sprite):
    def __init__(self, gambar, x, y, lebar, tinggi, kecepatan):
        super().__init__()
        self.lebar = lebar
        self.tinggi = tinggi
        self.kecepatan = kecepatan
        self.image = pygame.transform.scale(pygame.image.load(gambar), (self.lebar, self.tinggi))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def tampil(self):
        SCENE.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def gerak_kiri(self):
        TOMBOL = pygame.key.get_pressed()
        if TOMBOL[pygame.K_w] and self.rect.y > 0:
            self.rect.y -= self.kecepatan
        if TOMBOL[pygame.K_s] and self.rect.y < tinggi_scene - self.tinggi:
            self.rect.y += self.kecepatan
    def gerak_kanan(self):
        TOMBOL = pygame.key.get_pressed()
        if TOMBOL[pygame.K_a] and self.rect.y > 0:
            self.rect.y -= self.kecepatan
        if TOMBOL[pygame.K_d] and self.rect.y < tinggi_scene - self.tinggi:
            self.rect.y += self.kecepatan

PEMAIN1 = Player('ufobg.png', 50, 100, 50, 100, 10)
PEMAIN2 = Player('ufobg.png', 400, 100, 50, 100, 10)

FPS = pygame.time.Clock()

while GAME_ON:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            GAME_ON = False

    if not GAME_OVER:
        SCENE.blit(LATAR, (0, 0))
        PEMAIN1.gerak_kiri()
        PEMAIN2.gerak_kanan()
        PEMAIN1.tampil()
        PEMAIN2.tampil()

    pygame.display.update()
    FPS.tick(60)
