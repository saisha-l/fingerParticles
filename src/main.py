import pygame
import cv2

from config import (
    WINDOW_WIDTH, WINDOW_HEIGHT, FPS,
    CAMERA_INDEX, PINCH_THRESHOLD, SMOOTHING,
    PARTICLE_LIFETIME, PARTICLE_SPAWN_PER_FRAME,
    PARTICLE_SPEED_MIN, PARTICLE_SPEED_MAX,
    PARTICLE_SIZE_MIN, PARTICLE_SIZE_MAX,
    GRAVITY, SHOW_DEBUG
)
from camera import Camera
from hand_tracker import HandTracker
from gesture import detect_pinch, HandState
from particles import ParticleSystem
from renderer import Renderer
from utils import smooth_point


def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Finger Particle Demo")
    clock = pygame.time.Clock()

    camera = Camera(CAMERA_INDEX)
    tracker = HandTracker()
    particles = ParticleSystem()
    renderer = Renderer(screen)

    running = True
    smoothed_pinch = None
    last_state = HandState()

    try:
        while running:
            dt = clock.tick(FPS) / 1000.0

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            frame = camera.read()
            if frame is not None:
                thumb_tip, index_tip = tracker.process(frame)

                print("thumb:", thumb_tip, "index:", index_tip)

                state = detect_pinch(thumb_tip, index_tip, PINCH_THRESHOLD)

                if state.pinch_point is not None:
                    smoothed_pinch = smooth_point(smoothed_pinch, state.pinch_point, SMOOTHING)
                    state.pinch_point = smoothed_pinch

                last_state = state

                if state.pinching and state.pinch_point is not None:
                    particles.emit(
                        state.pinch_point[0],
                        state.pinch_point[1],
                        PARTICLE_SPAWN_PER_FRAME,
                        PARTICLE_SPEED_MIN,
                        PARTICLE_SPEED_MAX,
                        PARTICLE_LIFETIME,
                        PARTICLE_SIZE_MIN,
                        PARTICLE_SIZE_MAX,
                    )

                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frame_rgb = cv2.resize(frame_rgb, (WINDOW_WIDTH, WINDOW_HEIGHT))
                frame_surface = pygame.surfarray.make_surface(frame_rgb.swapaxes(0, 1))
                screen.blit(frame_surface, (0, 0))
            else:
                screen.fill((10, 10, 18))

            particles.update(dt, GRAVITY)
            renderer.draw_particles(particles.particles)

            if SHOW_DEBUG:
                renderer.draw_debug(last_state)

            pygame.display.flip()

    finally:
        tracker.close()
        camera.release()
        pygame.quit()


if __name__ == "__main__":
    main()