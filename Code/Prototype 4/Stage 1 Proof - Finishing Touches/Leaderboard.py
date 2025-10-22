import pygame
import sqlite3
import sys
from Settings import *

# Constants
#WIDTH, HEIGHT = 600, 600
#WHITE = (255, 255, 255)
#BLACK = (0, 0, 0)
FONT_SIZE = 40
MAX_RANKINGS_DISPLAYED = 10  # Set the maximum number of rankings to display


class Leaderboard:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Leaderboard")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(FONT, FONT_SIZE)

    def get_leaderboard(self):
        # Connect to the database
        conn = sqlite3.connect('Programming Project/Code/Prototype 3/Stage 2 Proof - Improvements/users.db')
        c = conn.cursor()

        # Retrieve user stats
        c.execute("SELECT * FROM stats ORDER BY enemy_defeated DESC")
        leaderboard = c.fetchall()

        # Close the connection
        conn.close()

        return leaderboard

    def display_leaderboard(self, leaderboard):
        self.screen.fill(WHITE)

        # Display leaderboard
        y = 50
        #for rank, user in enumerate(leaderboard, start=1):
        for rank, user in enumerate(leaderboard[:MAX_RANKINGS_DISPLAYED], start=1):
            text = f"{rank}. {user[0]} - Enemies Killed: {user[1]}"
            rendered_text = self.font.render(text, True, BLACK)
            text_rect = rendered_text.get_rect(center=(WIDTH // 2, y))
            self.screen.blit(rendered_text, text_rect)
            #self.screen.blit(rendered_text, (WIDTH // 2 - rendered_text.get_width() // 2, y))
            y += FONT_SIZE + 10

        pygame.display.flip()

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            leaderboard = self.get_leaderboard()
            self.display_leaderboard(leaderboard)

            self.clock.tick(30)

if __name__ == "__main__":
    leaderboard = Leaderboard()
    leaderboard.run()
