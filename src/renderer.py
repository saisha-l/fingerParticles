import pygame


class Renderer:
    def __init__(self, screen):
        self.screen = screen

    def draw_particles(self, particles):
        for p in particles:
            alpha = int(255 * p.alpha)
            color = (255, 180, 80, alpha)

            surf = pygame.Surface((p.size * 4, p.size * 4), pygame.SRCALPHA)
            pygame.draw.circle(surf, color, (p.size * 2, p.size * 2), p.size)
            self.screen.blit(surf, (p.x - p.size * 2, p.y - p.size * 2))

    def draw_debug(self, hand_state):
        if not hand_state.found:
            return

        if hand_state.thumb_tip:
            pygame.draw.circle(
                self.screen, (0, 255, 0),
                (int(hand_state.thumb_tip[0]), int(hand_state.thumb_tip[1])), 8
            )

        if hand_state.index_tip:
            pygame.draw.circle(
                self.screen, (0, 200, 255),
                (int(hand_state.index_tip[0]), int(hand_state.index_tip[1])), 8
            )

        if hand_state.thumb_tip and hand_state.index_tip:
            pygame.draw.line(
                self.screen, (255, 255, 255),
                hand_state.thumb_tip, hand_state.index_tip, 2
            )

        if hand_state.pinch_point:
            color = (255, 80, 80) if hand_state.pinching else (180, 180, 180)
            pygame.draw.circle(
                self.screen, color,
                (int(hand_state.pinch_point[0]), int(hand_state.pinch_point[1])), 10, 2
            )