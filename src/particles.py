import random
import math


class Particle:
    def __init__(self, x, y, vx, vy, life, size):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.life = life
        self.max_life = life
        self.size = size

    def update(self, dt, gravity):
        self.life -= dt
        self.vy += gravity * dt
        self.x += self.vx * dt
        self.y += self.vy * dt

    @property
    def alive(self):
        return self.life > 0

    @property
    def alpha(self):
        return max(0.0, self.life / self.max_life)


class ParticleSystem:
    def __init__(self):
        self.particles = []

    def emit(self, x, y, count, speed_min, speed_max, life, size_min, size_max):
        for _ in range(count):
            angle = random.uniform(0, math.tau)
            speed = random.uniform(speed_min, speed_max)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            size = random.randint(size_min, size_max)
            self.particles.append(Particle(x, y, vx, vy, life, size))

    def update(self, dt, gravity):
        for p in self.particles:
            p.update(dt, gravity)
        self.particles = [p for p in self.particles if p.alive]