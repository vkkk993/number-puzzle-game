import pygame
import random
import sys
import time

# ---------- Puzzle Functions ----------
def create_puzzle():
    while True:
        numbers = list(range(1, 9)) + [None]
        random.shuffle(numbers)
        puzzle = [numbers[i:i+3] for i in range(0, 9, 3)]
        if is_solvable(puzzle):
            return puzzle

def print_puzzle(puzzle):
    for row in puzzle:
        print(" ".join(str(num).rjust(2) if num is not None else "  " for num in row))

def get_empty_position(puzzle):
    for i in range(3):
        for j in range(3):
            if puzzle[i][j] is None:
                return i, j

def make_move(puzzle, row, col):
    empty_row, empty_col = get_empty_position(puzzle)
    puzzle[empty_row][empty_col] = puzzle[row][col]
    puzzle[row][col] = None

def is_solved(puzzle):
    goal = [1, 2, 3, 4, 5, 6, 7, 8, None]
    flat = [num for row in puzzle for num in row]
    return flat == goal

def is_solvable(puzzle):
    flat = [num for row in puzzle for num in row if num is not None]
    inversions = 0
    for i in range(len(flat)):
        for j in range(i+1, len(flat)):
            if flat[i] > flat[j]:
                inversions += 1
    return inversions % 2 == 0


# ---------- Game ----------
def main():
    pygame.init()
    screen = pygame.display.set_mode((300, 400))
    pygame.display.set_caption("Number Puzzle Game")

    font_big = pygame.font.Font(None, 60)
    font_small = pygame.font.Font(None, 36)

    def play_game():
        puzzle = create_puzzle()
        start_time = time.time()
        running = True
        win = False

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN and not win:
                    empty_row, empty_col = get_empty_position(puzzle)
                    if event.key == pygame.K_UP and empty_row < 2:
                        make_move(puzzle, empty_row+1, empty_col)
                    elif event.key == pygame.K_DOWN and empty_row > 0:
                        make_move(puzzle, empty_row-1, empty_col)
                    elif event.key == pygame.K_LEFT and empty_col < 2:
                        make_move(puzzle, empty_row, empty_col+1)
                    elif event.key == pygame.K_RIGHT and empty_col > 0:
                        make_move(puzzle, empty_row, empty_col-1)

            screen.fill((255, 255, 255))
            
            for i, row in enumerate(puzzle):
                for j, num in enumerate(row):
                    if num is not None:
                        text = font_big.render(str(num), True, (0, 0, 0))
                        rect = text.get_rect(center=(j*100+50, i*100+50))
                        screen.blit(text, rect)

            elapsed_time = int(time.time() - start_time)
            timer_text = font_small.render(f"Time: {elapsed_time} seconds", True, (0, 0, 0))
            screen.blit(timer_text, (10, 320))

            if is_solved(puzzle) and not win:
                win = True
                win_time = elapsed_time

          
            if win:
                pygame.draw.rect(screen, (200, 255, 200), (30, 120, 240, 160), border_radius=10)
                win_text = font_small.render("You Win!", True, (0, 100, 0))
                win_rect = win_text.get_rect(center=(150, 150))
                screen.blit(win_text, win_rect)

                time_text = font_small.render(f"Time: {win_time}s", True, (0, 0, 0))
                time_rect = time_text.get_rect(center=(150, 180))
                screen.blit(time_text, time_rect)  
                restart_rect = pygame.Rect(90, 210, 120, 40)
                pygame.draw.rect(screen, (100, 200, 100), restart_rect, border_radius=8)
                restart_text = font_small.render("Restart", True, (255, 255, 255))
                restart_text_rect = restart_text.get_rect(center=restart_rect.center)
                screen.blit(restart_text, restart_text_rect)

             
                if pygame.mouse.get_pressed()[0]:
                    if restart_rect.collidepoint(pygame.mouse.get_pos()):
                        return True 

            pygame.display.flip()

        return False

 
    while True:
        restart = play_game()
        if not restart:
            break


if __name__ == "__main__":
    main()
