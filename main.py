
import pygame

from logger import log_event, log_state
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from shot import Shot


def main():
    pygame.init()

    clock = pygame.time.Clock()
    dt = 0.0

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Asteroids")

    font = pygame.font.Font(None, 36)
    game_over_font = pygame.font.Font(None, 72)

    # Sprite groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Assign sprite containers
    Shot.containers = (shots, drawable, updatable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Player.containers = (updatable, drawable)

    # Create game objects
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    # Game variables
    score = 0
    game_over = False

    while True:

        # Event handling
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return

            # Restart game
            if game_over and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:

                    # Clear asteroids
                    for asteroid in list(asteroids):
                        asteroid.kill()

                    # Clear shots
                    for shot in list(shots):
                        shot.kill()

                    # Create new player
                    player = Player(
                        SCREEN_WIDTH / 2,
                        SCREEN_HEIGHT / 2
                    )

                    score = 0
                    game_over = False

        screen.fill("black")

        if not game_over:

            log_state()

            # Update game objects
            updatable.update(dt)

            # Check player collision
            for asteroid in asteroids:

                if asteroid.collides_with(player):

                    log_event("player_hit")
                    player.kill()

                    game_over = True

                    print("Game over!")
                    print(f"Final score: {score}")

                    break

            # Check shot collision
            if not game_over:

                for asteroid in list(asteroids):

                    for shot in list(shots):

                        if asteroid.collides_with(shot):

                            log_event("asteroid_shot")

                            shot.kill()
                            asteroid.split()

                            score += 100

                            break

        # Draw game objects
        for sprite in drawable:
            sprite.draw(screen)

        # Display score
        score_text = font.render(
            f"Score: {score}", True, "white"
        )

        screen.blit(score_text, (20, 20))

        # Game over screen
        if game_over:

            game_over_text = game_over_font.render(
                "GAME OVER", True, "red"
            )

            final_score = font.render(
                f"Final Score: {score}", True, "white"
            )

            restart_text = font.render(
                "Press R to Restart", True, "white"
            )

            screen.blit(
                game_over_text,
                game_over_text.get_rect(
                    center=(
                        SCREEN_WIDTH / 2,
                        SCREEN_HEIGHT / 2 - 60
                    )
                )
            )

            screen.blit(
                final_score,
                final_score.get_rect(
                    center=(
                        SCREEN_WIDTH / 2,
                        SCREEN_HEIGHT / 2
                    )
                )
            )

            screen.blit(
                restart_text,
                restart_text.get_rect(
                    center=(
                        SCREEN_WIDTH / 2,
                        SCREEN_HEIGHT / 2 + 50
                    )
                )
            )

        pygame.display.flip()

        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
