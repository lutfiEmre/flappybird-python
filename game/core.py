import json
import math
import random
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

import pygame


WIDTH = 480
HEIGHT = 720
FPS = 60
GROUND_HEIGHT = 110
GRAVITY = 1250
FLAP_VELOCITY = -380
PIPE_WIDTH = 84
BIRD_RADIUS = 18
BASE_PIPE_GAP = 210
MIN_PIPE_GAP = 142
BASE_PIPE_SPEED = 210
MAX_PIPE_SPEED = 430
BASE_PIPE_INTERVAL = 1.35
MIN_PIPE_INTERVAL = 0.78
STARTING_LIVES = 3
MAX_LIVES = 5

SKY_TOP = (110, 198, 255)
SKY_BOTTOM = (188, 235, 255)
PIPE_COLOR = (67, 170, 74)
PIPE_EDGE = (43, 124, 58)
GROUND_COLOR = (205, 179, 94)
GROUND_SHADE = (166, 138, 64)
GROUND_TOP = (235, 209, 120)
TEXT_COLOR = (23, 41, 58)
BIRD_COLOR = (255, 215, 0)
BIRD_WING = (240, 175, 35)
BIRD_BEAK = (247, 110, 42)
COIN_COLOR = (255, 198, 42)
COIN_INNER = (255, 228, 120)
RING_COLOR = (230, 86, 70)
RING_EDGE = (170, 42, 34)
SHIELD_COLOR = (76, 193, 231)
SHIELD_EDGE = (31, 129, 173)
LIFE_COLOR = (235, 74, 104)
LIFE_EDGE = (156, 42, 65)
BUBBLE_COLOR = (134, 224, 255)
BUBBLE_EDGE = (48, 149, 196)
BOOST_COLOR = (153, 102, 255)
BOOST_EDGE = (82, 50, 171)
MAGNET_COLOR = (255, 91, 91)
MAGNET_EDGE = (154, 44, 62)
PARTICLE_COLORS = (
    (255, 221, 92),
    (137, 222, 255),
    (255, 132, 132),
    (158, 113, 255),
)

SKINS = [
    {
        "id": "CLASSIC",
        "name": "CLASSIC",
        "cost": 0,
        "body": (255, 215, 0),
        "wing": (240, 175, 35),
        "beak": (247, 110, 42),
    },
    {
        "id": "RUBY",
        "name": "RUBY",
        "cost": 15,
        "body": (237, 75, 112),
        "wing": (174, 43, 83),
        "beak": (255, 176, 64),
    },
    {
        "id": "OCEAN",
        "name": "OCEAN",
        "cost": 25,
        "body": (70, 184, 232),
        "wing": (33, 116, 184),
        "beak": (255, 206, 77),
    },
    {
        "id": "FOREST",
        "name": "FOREST",
        "cost": 35,
        "body": (88, 196, 113),
        "wing": (38, 132, 78),
        "beak": (244, 149, 54),
    },
    {
        "id": "NIGHT",
        "name": "NIGHT",
        "cost": 50,
        "body": (72, 84, 156),
        "wing": (38, 44, 104),
        "beak": (232, 198, 74),
    },
]

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
HIGH_SCORE_FILE = DATA_DIR / "highscore.json"

GLYPHS = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01111", "10000", "10000", "10000", "10000", "10000", "01111"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01111", "10000", "10000", "10011", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("11111", "00100", "00100", "00100", "00100", "00100", "11111"),
    "J": ("11111", "00010", "00010", "00010", "10010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "10101", "01010"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00010", "00100", "01000", "11111"),
    "3": ("11110", "00001", "00001", "01110", "00001", "00001", "11110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "10000", "11110", "00001", "00001", "11110"),
    "6": ("01110", "10000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00001", "01110"),
    ":": ("00000", "00100", "00100", "00000", "00100", "00100", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "00100", "00100"),
    "<": ("00010", "00100", "01000", "10000", "01000", "00100", "00010"),
    ">": ("01000", "00100", "00010", "00001", "00010", "00100", "01000"),
    "?": ("01110", "10001", "00001", "00010", "00100", "00000", "00100"),
    " ": ("000", "000", "000", "000", "000", "000", "000"),
}


@dataclass
class Bird:
    x: float
    y: float
    velocity: float = 0.0
    tilt: float = 0.0

    def flap(self) -> None:
        self.velocity = FLAP_VELOCITY

    def update(self, dt: float) -> None:
        self.velocity += GRAVITY * dt
        self.velocity = min(self.velocity, 700)
        self.y += self.velocity * dt
        self.tilt = max(-30.0, min(60.0, self.velocity * 0.09))

    @property
    def rect(self) -> pygame.Rect:
        return pygame.Rect(
            int(self.x - BIRD_RADIUS),
            int(self.y - BIRD_RADIUS),
            BIRD_RADIUS * 2,
            BIRD_RADIUS * 2,
        )


@dataclass
class PipePair:
    x: float
    gap_center: float
    gap_size: float
    passed: bool = False
    moving: bool = False
    amplitude: float = 0.0
    frequency: float = 0.0
    phase: float = 0.0
    min_center: float = 0.0
    max_center: float = 0.0
    current_center: Optional[float] = None

    def update(self, dt: float, speed: float, elapsed: float) -> None:
        self.x -= speed * dt
        if self.current_center is None:
            self.current_center = self.gap_center
        if self.moving:
            center = self.gap_center + math.sin(elapsed * self.frequency + self.phase) * self.amplitude
            if self.min_center < self.max_center:
                center = max(self.min_center, min(self.max_center, center))
            self.current_center = center
        else:
            self.current_center = self.gap_center

    def _center(self) -> float:
        return self.gap_center if self.current_center is None else self.current_center

    @property
    def top_rect(self) -> pygame.Rect:
        gap_top = int(self._center() - self.gap_size / 2)
        return pygame.Rect(int(self.x), 0, PIPE_WIDTH, max(0, gap_top))

    @property
    def bottom_rect(self) -> pygame.Rect:
        gap_bottom = int(self._center() + self.gap_size / 2)
        ground_top = HEIGHT - GROUND_HEIGHT
        return pygame.Rect(int(self.x), gap_bottom, PIPE_WIDTH, max(0, ground_top - gap_bottom))


@dataclass
class Coin:
    x: float
    y: float
    radius: float = 10.0
    phase: float = 0.0
    base_y: float = 0.0

    def __post_init__(self) -> None:
        if self.base_y == 0.0:
            self.base_y = self.y
        if self.phase == 0.0:
            self.phase = random.uniform(0.0, math.tau)

    def update(self, dt: float, speed: float, elapsed: float) -> None:
        self.x -= speed * dt
        self.y = self.base_y + math.sin(elapsed * 6.0 + self.phase) * 6.0


@dataclass
class ShieldPower:
    x: float
    y: float
    radius: float = 14.0
    phase: float = 0.0

    def __post_init__(self) -> None:
        if self.phase == 0.0:
            self.phase = random.uniform(0.0, math.tau)

    def update(self, dt: float, speed: float, elapsed: float) -> None:
        self.x -= speed * dt
        self.y += math.sin(elapsed * 2.4 + self.phase) * 0.22


@dataclass
class LifePower:
    x: float
    y: float
    radius: float = 15.0
    phase: float = 0.0
    base_y: float = 0.0

    def __post_init__(self) -> None:
        if self.phase == 0.0:
            self.phase = random.uniform(0.0, math.tau)
        if self.base_y == 0.0:
            self.base_y = self.y

    def update(self, dt: float, speed: float, elapsed: float) -> None:
        self.x -= speed * dt
        self.y = self.base_y + math.sin(elapsed * 3.2 + self.phase) * 10.0


@dataclass
class BubbleOrb:
    x: float
    y: float
    radius: float
    phase: float
    base_y: float = 0.0

    def __post_init__(self) -> None:
        if self.base_y == 0.0:
            self.base_y = self.y

    def update(self, dt: float, speed: float, elapsed: float) -> None:
        self.x -= speed * dt
        self.y = self.base_y + math.sin(elapsed * 4.2 + self.phase) * 14.0


@dataclass
class ScoreBoost:
    x: float
    y: float
    radius: float = 15.0
    phase: float = 0.0

    def __post_init__(self) -> None:
        if self.phase == 0.0:
            self.phase = random.uniform(0.0, math.tau)

    def update(self, dt: float, speed: float, elapsed: float) -> None:
        self.x -= speed * dt
        self.y += math.sin(elapsed * 3.0 + self.phase) * 0.3


@dataclass
class MagnetPower:
    x: float
    y: float
    radius: float = 15.0
    phase: float = 0.0

    def __post_init__(self) -> None:
        if self.phase == 0.0:
            self.phase = random.uniform(0.0, math.tau)

    def update(self, dt: float, speed: float, elapsed: float) -> None:
        self.x -= speed * dt
        self.y += math.sin(elapsed * 3.4 + self.phase) * 0.28


@dataclass
class Particle:
    x: float
    y: float
    vx: float
    vy: float
    life: float
    color: tuple[int, int, int]
    radius: float

    def update(self, dt: float) -> None:
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.vy += 120 * dt
        self.life -= dt


@dataclass
class RingObstacle:
    x: float
    y: float
    radius: float
    thickness: float
    amplitude: float
    frequency: float
    phase: float
    base_y: float = 0.0

    def __post_init__(self) -> None:
        if self.base_y == 0.0:
            self.base_y = self.y

    def update(self, dt: float, speed: float, elapsed: float) -> None:
        self.x -= speed * dt
        self.y = self.base_y + math.sin(elapsed * self.frequency + self.phase) * self.amplitude

    def collides_circle(self, x: float, y: float, radius: float) -> bool:
        distance = math.hypot(x - self.x, y - self.y)
        inner_radius = max(24.0, self.radius - self.thickness)
        return distance + radius >= inner_radius and distance - radius <= self.radius


class FlappyGame:
    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption("Flappy Sky")
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.background = self._build_background()
        (
            self.high_score,
            self.best_coins,
            self.best_bubbles,
            self.total_coins,
            self.total_missions,
            self.unlocked_skins,
            self.selected_skin,
        ) = self._load_records()
        self.record_dirty = False
        self.state = "START"
        self.market_index = self._skin_index(self.selected_skin)
        self.running = True
        self.idle_time = 0.0
        self.clouds = self._build_clouds()
        self.reset_round()

    def reset_round(self) -> None:
        self.bird = Bird(WIDTH * 0.28, HEIGHT * 0.45)
        self.pipes: list[PipePair] = []
        self.coins: list[Coin] = []
        self.rings: list[RingObstacle] = []
        self.shields: list[ShieldPower] = []
        self.life_powers: list[LifePower] = []
        self.bubbles: list[BubbleOrb] = []
        self.score_boosts: list[ScoreBoost] = []
        self.magnets: list[MagnetPower] = []
        self.particles: list[Particle] = []
        self.spawn_timer = 0.0
        self.ring_spawn_timer = 0.0
        self.shield_spawn_timer = 0.0
        self.life_spawn_timer = 0.0
        self.bubble_spawn_timer = 0.0
        self.boost_spawn_timer = 0.0
        self.magnet_spawn_timer = 0.0
        self.next_ring_interval = random.uniform(4.4, 6.2)
        self.next_shield_interval = random.uniform(7.8, 11.0)
        self.next_life_interval = random.uniform(11.5, 16.5)
        self.next_bubble_interval = random.uniform(2.2, 3.4)
        self.next_boost_interval = random.uniform(9.5, 14.5)
        self.next_magnet_interval = random.uniform(8.0, 12.5)
        self.score = 0
        self.coins_collected = 0
        self.bubbles_collected = 0
        self.score_flash = 0.0
        self.elapsed = 0.0
        self.ground_offset = 0.0
        self.last_gap_center = HEIGHT * 0.45
        self.lives = STARTING_LIVES
        self.revive_timer = 0.0
        self.invuln_timer = 0.0
        self.shield_active_timer = 0.0
        self.score_boost_timer = 0.0
        self.magnet_timer = 0.0
        self.pipe_streak = 0
        self.mission_complete = False
        self.mission_text = random.choice(("COLLECT COINS", "COLLECT BUBBLES", "REACH SCORE"))
        self.mission_goal = {"COLLECT COINS": 8, "COLLECT BUBBLES": 10, "REACH SCORE": 15}[self.mission_text]
        self.toast_text = ""
        self.toast_timer = 0.0
        self.achievements = {
            "FIRST COIN": False,
            "SCORE 10": False,
            "PERFECT 5": False,
            "EXTRA LIFE": False,
            "BUBBLE 10": False,
            "DOUBLE SCORE": False,
            "MISSION DONE": False,
            "MAGNET MODE": False,
        }

    def start_round(self) -> None:
        self.reset_round()
        self.state = "PLAYING"

    def _build_background(self) -> pygame.Surface:
        surface = pygame.Surface((WIDTH, HEIGHT))
        for y in range(HEIGHT):
            t = y / HEIGHT
            r = int(SKY_TOP[0] * (1 - t) + SKY_BOTTOM[0] * t)
            g = int(SKY_TOP[1] * (1 - t) + SKY_BOTTOM[1] * t)
            b = int(SKY_TOP[2] * (1 - t) + SKY_BOTTOM[2] * t)
            pygame.draw.line(surface, (r, g, b), (0, y), (WIDTH, y))
        pygame.draw.circle(surface, (255, 246, 196), (WIDTH - 82, 92), 42)
        return surface

    def _build_clouds(self) -> list[dict]:
        clouds = []
        for _ in range(6):
            clouds.append(
                {
                    "x": random.uniform(0, WIDTH),
                    "y": random.uniform(45, HEIGHT * 0.5),
                    "size": random.uniform(22, 46),
                    "speed": random.uniform(14, 35),
                }
            )
        return clouds

    def _load_records(self) -> tuple[int, int, int, int, int, set[str], str]:
        try:
            if not HIGH_SCORE_FILE.exists():
                DATA_DIR.mkdir(parents=True, exist_ok=True)
                HIGH_SCORE_FILE.write_text(
                    '{"high_score": 0, "best_coins": 0, "best_bubbles": 0, "total_coins": 0, "total_missions": 0, "unlocked_skins": ["CLASSIC"], "selected_skin": "CLASSIC"}',
                    encoding="utf-8",
                )
                return 0, 0, 0, 0, 0, {"CLASSIC"}, "CLASSIC"
            data = json.loads(HIGH_SCORE_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                high_score = max(0, int(data.get("high_score", 0)))
                best_coins = max(0, int(data.get("best_coins", 0)))
                best_bubbles = max(0, int(data.get("best_bubbles", 0)))
                total_coins = max(0, int(data.get("total_coins", best_coins)))
                total_missions = max(0, int(data.get("total_missions", 0)))
                unlocked = data.get("unlocked_skins", ["CLASSIC"])
                if not isinstance(unlocked, list):
                    unlocked = ["CLASSIC"]
                unlocked_skins = {str(item).upper() for item in unlocked}
                available_ids = {skin["id"] for skin in SKINS}
                unlocked_skins = {item for item in unlocked_skins if item in available_ids}
                unlocked_skins.add("CLASSIC")
                selected_skin = str(data.get("selected_skin", "CLASSIC")).upper()
                if selected_skin not in unlocked_skins:
                    selected_skin = "CLASSIC"
                return high_score, best_coins, best_bubbles, total_coins, total_missions, unlocked_skins, selected_skin
            return 0, 0, 0, 0, 0, {"CLASSIC"}, "CLASSIC"
        except Exception:
            return 0, 0, 0, 0, 0, {"CLASSIC"}, "CLASSIC"

    def _save_records(self) -> None:
        try:
            DATA_DIR.mkdir(parents=True, exist_ok=True)
            payload = {
                "high_score": int(self.high_score),
                "best_coins": int(self.best_coins),
                "best_bubbles": int(self.best_bubbles),
                "total_coins": int(self.total_coins),
                "total_missions": int(self.total_missions),
                "unlocked_skins": sorted(self.unlocked_skins),
                "selected_skin": self.selected_skin,
            }
            HIGH_SCORE_FILE.write_text(json.dumps(payload), encoding="utf-8")
        except Exception:
            pass

    def _skin_index(self, skin_id: str) -> int:
        for index, skin in enumerate(SKINS):
            if skin["id"] == skin_id:
                return index
        return 0

    def _active_skin(self) -> dict:
        for skin in SKINS:
            if skin["id"] == self.selected_skin:
                return skin
        return SKINS[0]

    def _difficulty_level(self, score_value: Optional[int] = None) -> int:
        score_check = self.score if score_value is None else score_value
        if score_check >= 45:
            return 6
        if score_check >= 30:
            return 5
        if score_check >= 20:
            return 4
        if score_check >= 15:
            return 3
        if score_check >= 8:
            return 2
        return 1

    def _current_pipe_gap(self) -> float:
        level = self._difficulty_level()
        gap = BASE_PIPE_GAP - self.elapsed * 3.4 - (level - 1) * 7.0
        return max(MIN_PIPE_GAP, gap)

    def _current_pipe_speed(self) -> float:
        level = self._difficulty_level()
        speed = BASE_PIPE_SPEED + self.elapsed * 10.0 + (level - 1) * 24.0
        return min(MAX_PIPE_SPEED, speed)

    def _current_spawn_interval(self) -> float:
        level = self._difficulty_level()
        interval = BASE_PIPE_INTERVAL - self.elapsed * 0.010 - (level - 1) * 0.045
        return max(MIN_PIPE_INTERVAL, interval)

    def _spawn_pipe(self) -> None:
        gap = self._current_pipe_gap()
        level = self._difficulty_level()
        ground_top = HEIGHT - GROUND_HEIGHT
        min_center = 130 + gap / 2
        max_center = ground_top - 95 - gap / 2
        shift = random.uniform(-110, 110)
        center = self.last_gap_center + shift
        center = max(min_center, min(max_center, center))
        self.last_gap_center = center

        moving = False
        amplitude = 0.0
        frequency = 0.0
        phase = 0.0

        moving_chance = {2: 0.35, 3: 0.55, 4: 0.7, 5: 0.82, 6: 0.92}.get(level, 0.0)
        if random.random() < moving_chance:
            moving = True
            amplitude = {2: 20.0, 3: 30.0, 4: 42.0, 5: 50.0, 6: 58.0}.get(level, 18.0)
            frequency = {2: 1.3, 3: 1.6, 4: 1.95, 5: 2.2, 6: 2.45}.get(level, 1.25)
            phase = random.uniform(0.0, math.tau)

        self.pipes.append(
            PipePair(
                x=WIDTH + 24,
                gap_center=center,
                gap_size=gap,
                moving=moving,
                amplitude=amplitude,
                frequency=frequency,
                phase=phase,
                min_center=min_center,
                max_center=max_center,
            )
        )

        if random.random() < 0.92:
            coin_y = center + random.uniform(-gap * 0.22, gap * 0.22)
            coin_y = max(95, min(HEIGHT - GROUND_HEIGHT - 55, coin_y))
            self.coins.append(Coin(WIDTH + PIPE_WIDTH * 0.5 + 18, coin_y))
            if level >= 3 and random.random() < 0.4:
                offset_y = random.uniform(-30, 30)
                extra_y = max(95, min(HEIGHT - GROUND_HEIGHT - 55, coin_y + offset_y))
                self.coins.append(Coin(WIDTH + PIPE_WIDTH + 60, extra_y))

    def _spawn_ring(self) -> None:
        if any(pipe.x > WIDTH - 60 for pipe in self.pipes):
            return
        ground_top = HEIGHT - GROUND_HEIGHT
        radius = random.uniform(50, 60)
        y_min = 110 + radius
        y_max = ground_top - 65 - radius
        if y_min >= y_max:
            return
        y = random.uniform(y_min, y_max)
        ring = RingObstacle(
            x=WIDTH + 270,
            y=y,
            radius=radius,
            thickness=7,
            amplitude=random.uniform(12, 24),
            frequency=random.uniform(1.0, 1.55),
            phase=random.uniform(0.0, math.tau),
        )
        self.rings.append(ring)

    def _spawn_shield(self) -> None:
        ground_top = HEIGHT - GROUND_HEIGHT
        y = random.uniform(130, ground_top - 120)
        self.shields.append(ShieldPower(WIDTH + 90, y))

    def _spawn_life_power(self) -> None:
        if self.lives >= MAX_LIVES:
            return
        ground_top = HEIGHT - GROUND_HEIGHT
        y = random.uniform(130, ground_top - 125)
        self.life_powers.append(LifePower(WIDTH + 110, y))

    def _spawn_bubble(self) -> None:
        ground_top = HEIGHT - GROUND_HEIGHT
        y = random.uniform(95, ground_top - 70)
        radius = random.uniform(10, 16)
        phase = random.uniform(0.0, math.tau)
        self.bubbles.append(BubbleOrb(WIDTH + 70, y, radius, phase))

    def _spawn_score_boost(self) -> None:
        ground_top = HEIGHT - GROUND_HEIGHT
        y = random.uniform(135, ground_top - 125)
        self.score_boosts.append(ScoreBoost(WIDTH + 120, y))

    def _spawn_magnet(self) -> None:
        ground_top = HEIGHT - GROUND_HEIGHT
        y = random.uniform(135, ground_top - 125)
        self.magnets.append(MagnetPower(WIDTH + 115, y))

    def _burst(self, x: float, y: float, count: int, color: Optional[tuple[int, int, int]] = None) -> None:
        for _ in range(count):
            angle = random.uniform(0.0, math.tau)
            speed = random.uniform(45, 155)
            particle_color = color if color is not None else random.choice(PARTICLE_COLORS)
            self.particles.append(
                Particle(
                    x=x,
                    y=y,
                    vx=math.cos(angle) * speed,
                    vy=math.sin(angle) * speed,
                    life=random.uniform(0.32, 0.68),
                    color=particle_color,
                    radius=random.uniform(2.0, 4.4),
                )
            )

    def _mission_progress(self) -> int:
        if self.mission_text == "COLLECT COINS":
            return min(self.mission_goal, self.coins_collected)
        if self.mission_text == "COLLECT BUBBLES":
            return min(self.mission_goal, self.bubbles_collected)
        return min(self.mission_goal, self.score)

    def _check_mission(self) -> None:
        if self.mission_complete:
            return
        if self._mission_progress() >= self.mission_goal:
            self.mission_complete = True
            self.total_missions += 1
            self.total_coins += 5
            self.record_dirty = True
            self._unlock_achievement("MISSION DONE")
            self.toast_text = "MISSION REWARD"
            self.toast_timer = 1.8

    def _collides_pipe(self, bird_rect: pygame.Rect) -> bool:
        for pipe in self.pipes:
            if bird_rect.colliderect(pipe.top_rect) or bird_rect.colliderect(pipe.bottom_rect):
                return True
        return False

    def _collides_ring(self, x: float, y: float, radius: float) -> bool:
        for ring in self.rings:
            if any(abs((pipe.x + PIPE_WIDTH / 2) - ring.x) < PIPE_WIDTH + ring.radius for pipe in self.pipes):
                continue
            if ring.collides_circle(x, y, radius):
                return True
        return False

    def _circle_hit(self, x1: float, y1: float, r1: float, x2: float, y2: float, r2: float) -> bool:
        return (x1 - x2) ** 2 + (y1 - y2) ** 2 <= (r1 + r2) ** 2

    def _update_clouds(self, dt: float, speed_factor: float) -> None:
        for cloud in self.clouds:
            cloud["x"] -= cloud["speed"] * dt * speed_factor
            if cloud["x"] < -100:
                cloud["x"] = WIDTH + random.uniform(20, 120)
                cloud["y"] = random.uniform(45, HEIGHT * 0.5)
                cloud["size"] = random.uniform(22, 46)
                cloud["speed"] = random.uniform(14, 35)

    def _glyph_width(self, ch: str) -> int:
        glyph = GLYPHS.get(ch, GLYPHS["?"])
        return len(glyph[0])

    def _measure_text(self, text: str, scale: int) -> tuple[int, int]:
        if not text:
            return 0, 0
        text = text.upper()
        width = 0
        for index, ch in enumerate(text):
            width += self._glyph_width(ch) * scale
            if index < len(text) - 1:
                width += scale
        height = 7 * scale
        return width, height

    def _draw_text(
        self,
        text: str,
        x: int,
        y: int,
        scale: int,
        color: tuple[int, int, int],
        center: bool = False,
    ) -> None:
        text = text.upper()
        if center:
            width, height = self._measure_text(text, scale)
            x -= width // 2
            y -= height // 2
        cursor_x = x
        for ch in text:
            glyph = GLYPHS.get(ch, GLYPHS["?"])
            for row, line in enumerate(glyph):
                for col, pixel in enumerate(line):
                    if pixel == "1":
                        self.screen.fill(color, (cursor_x + col * scale, y + row * scale, scale, scale))
            cursor_x += len(glyph[0]) * scale + scale

    def _unlock_achievement(self, key: str) -> None:
        if key in self.achievements and not self.achievements[key]:
            self.achievements[key] = True
            self.toast_text = f"ACHIEVEMENT {key}"
            self.toast_timer = 2.2

    def _market_select(self) -> None:
        skin = SKINS[self.market_index]
        skin_id = skin["id"]
        cost = int(skin["cost"])
        if skin_id in self.unlocked_skins:
            self.selected_skin = skin_id
            self.toast_text = f"EQUIPPED {skin_id}"
            self.toast_timer = 1.4
            self.record_dirty = True
            self._save_records()
            self.record_dirty = False
            return
        if self.total_coins >= cost:
            self.total_coins -= cost
            self.unlocked_skins.add(skin_id)
            self.selected_skin = skin_id
            self.toast_text = f"UNLOCKED {skin_id}"
            self.toast_timer = 1.6
            self.record_dirty = True
            self._save_records()
            self.record_dirty = False
        else:
            needed = cost - self.total_coins
            self.toast_text = f"NEED {needed} COINS"
            self.toast_timer = 1.6

    def _register_pipe_pass(self) -> None:
        gain = 2 if self.score_boost_timer > 0 else 1
        self.score += gain
        self.score_flash = 0.22
        self.pipe_streak += 1
        if self.score >= 10:
            self._unlock_achievement("SCORE 10")
        if self.pipe_streak >= 5:
            self._unlock_achievement("PERFECT 5")
        if self.score > self.high_score:
            self.high_score = self.score
            self.record_dirty = True
        self._check_mission()

    def _trim_nearby_hazards(self) -> None:
        safe_x = self.bird.x + 190
        self.pipes = [pipe for pipe in self.pipes if pipe.x > safe_x]
        self.rings = [ring for ring in self.rings if ring.x > safe_x]
        self.coins = [coin for coin in self.coins if coin.x > self.bird.x + 120]
        self.shields = [shield for shield in self.shields if shield.x > self.bird.x + 120]
        self.life_powers = [life for life in self.life_powers if life.x > self.bird.x + 120]
        self.bubbles = [bubble for bubble in self.bubbles if bubble.x > self.bird.x + 120]
        self.score_boosts = [boost for boost in self.score_boosts if boost.x > self.bird.x + 120]
        self.magnets = [magnet for magnet in self.magnets if magnet.x > self.bird.x + 120]
        self.spawn_timer = 0.0

    def _handle_hit(self) -> None:
        self.pipe_streak = 0
        if self.lives > 1:
            self.lives -= 1
            self.state = "REVIVE"
            self.revive_timer = 0.95
            self.invuln_timer = 1.25
            self.shield_active_timer = 0.0
            self.score_boost_timer = 0.0
            self.bird.y = HEIGHT * 0.42
            self.bird.velocity = 0.0
            self.bird.tilt = 0.0
            self._trim_nearby_hazards()
            self._burst(self.bird.x, self.bird.y, 12, (255, 132, 132))
            self.toast_text = "LIFE LOST"
            self.toast_timer = 1.0
        else:
            self.lives = 0
            self.state = "GAME_OVER"
            self.shield_active_timer = 0.0
            self.score_boost_timer = 0.0
            self.magnet_timer = 0.0
            self._burst(self.bird.x, self.bird.y, 18, (255, 132, 132))
            if self.score > self.high_score:
                self.high_score = self.score
                self.record_dirty = True
            if self.coins_collected > self.best_coins:
                self.best_coins = self.coins_collected
                self.record_dirty = True
            if self.bubbles_collected > self.best_bubbles:
                self.best_bubbles = self.bubbles_collected
                self.record_dirty = True
            if self.record_dirty:
                self._save_records()
                self.record_dirty = False

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.QUIT:
            self.running = False
            return
        if event.type != pygame.KEYDOWN:
            return
        if event.key == pygame.K_ESCAPE:
            if self.state == "MARKET":
                self.state = "START"
            else:
                self.running = False
            return
        if self.state == "MARKET":
            if event.key in (pygame.K_LEFT, pygame.K_a):
                self.market_index = (self.market_index - 1) % len(SKINS)
                return
            if event.key in (pygame.K_RIGHT, pygame.K_d):
                self.market_index = (self.market_index + 1) % len(SKINS)
                return
            if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                self._market_select()
                return
            if event.key in (pygame.K_m, pygame.K_BACKSPACE):
                self.state = "START"
                return
            return
        if event.key == pygame.K_m and self.state in ("START", "GAME_OVER"):
            self.state = "MARKET"
            self.market_index = self._skin_index(self.selected_skin)
            return
        if event.key == pygame.K_p:
            if self.state == "PLAYING":
                self.state = "PAUSED"
            elif self.state == "PAUSED":
                self.state = "PLAYING"
            return
        if event.key in (pygame.K_SPACE, pygame.K_UP):
            if self.state == "START":
                self.start_round()
                self.bird.flap()
                return
            if self.state == "PLAYING":
                self.bird.flap()
                return
            if self.state == "GAME_OVER":
                self.start_round()
                self.bird.flap()
                return
        if event.key == pygame.K_r and self.state == "GAME_OVER":
            self.start_round()

    def update(self, dt: float) -> None:
        if self.state == "START":
            self.idle_time += dt
            self.bird.y = HEIGHT * 0.45 + math.sin(self.idle_time * 3.2) * 13
            self.bird.velocity = 0
            self.bird.tilt = math.sin(self.idle_time * 2.8) * 6
            self.ground_offset += 140 * dt
            self._update_clouds(dt, 1.0)
            if self.toast_timer > 0:
                self.toast_timer = max(0.0, self.toast_timer - dt)
            return

        if self.state == "MARKET":
            self.idle_time += dt
            self.bird.y = HEIGHT * 0.45 + math.sin(self.idle_time * 3.2) * 13
            self.bird.velocity = 0
            self.bird.tilt = math.sin(self.idle_time * 2.8) * 6
            self.ground_offset += 90 * dt
            self._update_clouds(dt, 0.7)
            if self.toast_timer > 0:
                self.toast_timer = max(0.0, self.toast_timer - dt)
            return

        if self.state == "PAUSED":
            return

        if self.state == "GAME_OVER":
            self.ground_offset += 60 * dt
            self._update_clouds(dt, 0.6)
            if self.toast_timer > 0:
                self.toast_timer = max(0.0, self.toast_timer - dt)
            return

        if self.state == "REVIVE":
            self.ground_offset += 95 * dt
            self._update_clouds(dt, 0.8)
            self.revive_timer = max(0.0, self.revive_timer - dt)
            self.invuln_timer = max(0.0, self.invuln_timer - dt)
            if self.toast_timer > 0:
                self.toast_timer = max(0.0, self.toast_timer - dt)
            if self.revive_timer <= 0:
                self.state = "PLAYING"
            return

        self.elapsed += dt
        self.score_flash = max(0.0, self.score_flash - dt)
        self.invuln_timer = max(0.0, self.invuln_timer - dt)
        self.shield_active_timer = max(0.0, self.shield_active_timer - dt)
        self.score_boost_timer = max(0.0, self.score_boost_timer - dt)
        self.magnet_timer = max(0.0, self.magnet_timer - dt)
        if self.toast_timer > 0:
            self.toast_timer = max(0.0, self.toast_timer - dt)
            if self.toast_timer == 0:
                self.toast_text = ""

        pipe_speed = self._current_pipe_speed()
        self.spawn_timer += dt
        self.ring_spawn_timer += dt
        self.shield_spawn_timer += dt
        self.life_spawn_timer += dt
        self.bubble_spawn_timer += dt
        self.boost_spawn_timer += dt
        self.magnet_spawn_timer += dt
        self.ground_offset += pipe_speed * dt * 0.6
        self._update_clouds(dt, 1.2)

        interval = self._current_spawn_interval()
        while self.spawn_timer >= interval:
            self.spawn_timer -= interval
            self._spawn_pipe()
            interval = self._current_spawn_interval()

        level = self._difficulty_level()
        if level >= 3 and self.ring_spawn_timer >= self.next_ring_interval:
            self.ring_spawn_timer = 0.0
            self.next_ring_interval = random.uniform(4.4, 6.4)
            self._spawn_ring()

        if level >= 2 and self.shield_spawn_timer >= self.next_shield_interval:
            self.shield_spawn_timer = 0.0
            self.next_shield_interval = random.uniform(7.8, 11.2)
            if len(self.shields) < 1:
                self._spawn_shield()

        if self.bubble_spawn_timer >= self.next_bubble_interval:
            self.bubble_spawn_timer = 0.0
            self.next_bubble_interval = random.uniform(1.9, 3.1)
            if len(self.bubbles) < 5:
                self._spawn_bubble()

        if level >= 2 and self.life_spawn_timer >= self.next_life_interval:
            self.life_spawn_timer = 0.0
            self.next_life_interval = random.uniform(12.5, 17.0)
            if len(self.life_powers) < 1:
                self._spawn_life_power()

        if level >= 3 and self.boost_spawn_timer >= self.next_boost_interval:
            self.boost_spawn_timer = 0.0
            self.next_boost_interval = random.uniform(10.0, 15.0)
            if len(self.score_boosts) < 1:
                self._spawn_score_boost()

        if level >= 2 and self.magnet_spawn_timer >= self.next_magnet_interval:
            self.magnet_spawn_timer = 0.0
            self.next_magnet_interval = random.uniform(9.0, 13.5)
            if len(self.magnets) < 1:
                self._spawn_magnet()

        self.bird.update(dt)

        for pipe in self.pipes:
            pipe.update(dt, pipe_speed, self.elapsed)
        for coin in self.coins:
            coin.update(dt, pipe_speed, self.elapsed)
        for ring in self.rings:
            ring.update(dt, pipe_speed * 1.12, self.elapsed)
        for shield in self.shields:
            shield.update(dt, pipe_speed * 0.95, self.elapsed)
        for life in self.life_powers:
            life.update(dt, pipe_speed * 0.9, self.elapsed)
        for bubble in self.bubbles:
            bubble.update(dt, pipe_speed * 0.72, self.elapsed)
        for boost in self.score_boosts:
            boost.update(dt, pipe_speed * 0.9, self.elapsed)
        for magnet in self.magnets:
            magnet.update(dt, pipe_speed * 0.9, self.elapsed)
        for particle in self.particles:
            particle.update(dt)

        if self.magnet_timer > 0:
            for item in [*self.coins, *self.bubbles]:
                dx = self.bird.x - item.x
                dy = self.bird.y - item.y
                distance = max(1.0, math.hypot(dx, dy))
                if distance < 165:
                    pull = 450 * dt
                    item.x += dx / distance * pull
                    item.y += dy / distance * pull

        self.pipes = [pipe for pipe in self.pipes if pipe.x + PIPE_WIDTH > -15]
        self.coins = [coin for coin in self.coins if coin.x + coin.radius > -20]
        self.rings = [ring for ring in self.rings if ring.x + ring.radius > -20]
        self.shields = [shield for shield in self.shields if shield.x + shield.radius > -20]
        self.life_powers = [life for life in self.life_powers if life.x + life.radius > -20]
        self.bubbles = [bubble for bubble in self.bubbles if bubble.x + bubble.radius > -20]
        self.score_boosts = [boost for boost in self.score_boosts if boost.x + boost.radius > -20]
        self.magnets = [magnet for magnet in self.magnets if magnet.x + magnet.radius > -20]
        self.particles = [particle for particle in self.particles if particle.life > 0]

        for pipe in self.pipes:
            if not pipe.passed and pipe.x + PIPE_WIDTH < self.bird.x:
                pipe.passed = True
                self._register_pipe_pass()

        for coin in self.coins[:]:
            if self._circle_hit(self.bird.x, self.bird.y, BIRD_RADIUS, coin.x, coin.y, coin.radius):
                self.coins.remove(coin)
                self.coins_collected += 1
                self.total_coins += 1
                self.record_dirty = True
                self.score_flash = max(self.score_flash, 0.24)
                self._burst(coin.x, coin.y, 8, COIN_COLOR)
                self._unlock_achievement("FIRST COIN")
                if self.coins_collected % 5 == 0:
                    self.score += 2
                    self.score_flash = max(self.score_flash, 0.33)
                    if self.score > self.high_score:
                        self.high_score = self.score
                        self.record_dirty = True
                if self.coins_collected > self.best_coins:
                    self.best_coins = self.coins_collected
                    self.record_dirty = True
                self._check_mission()

        for shield in self.shields[:]:
            if self._circle_hit(self.bird.x, self.bird.y, BIRD_RADIUS, shield.x, shield.y, shield.radius):
                self.shields.remove(shield)
                self.shield_active_timer = max(self.shield_active_timer, 5.0)
                self._burst(shield.x, shield.y, 10, SHIELD_COLOR)
                self.toast_text = "SHIELD ON"
                self.toast_timer = 1.3

        for life in self.life_powers[:]:
            if self._circle_hit(self.bird.x, self.bird.y, BIRD_RADIUS, life.x, life.y, life.radius):
                self.life_powers.remove(life)
                if self.lives < MAX_LIVES:
                    self.lives += 1
                self.score += 1
                self.score_flash = max(self.score_flash, 0.35)
                self._burst(life.x, life.y, 12, LIFE_COLOR)
                self._unlock_achievement("EXTRA LIFE")
                self.toast_text = "EXTRA LIFE"
                self.toast_timer = 1.4
                if self.score > self.high_score:
                    self.high_score = self.score
                    self.record_dirty = True
                self._check_mission()

        for bubble in self.bubbles[:]:
            if self._circle_hit(self.bird.x, self.bird.y, BIRD_RADIUS, bubble.x, bubble.y, bubble.radius):
                self.bubbles.remove(bubble)
                self.bubbles_collected += 1
                self.score += 1
                self.score_flash = max(self.score_flash, 0.26)
                self._burst(bubble.x, bubble.y, 7, BUBBLE_COLOR)
                if self.bubbles_collected % 5 == 0:
                    self.shield_active_timer = max(self.shield_active_timer, 2.5)
                    self.toast_text = "BUBBLE BONUS"
                    self.toast_timer = 1.2
                if self.bubbles_collected >= 10:
                    self._unlock_achievement("BUBBLE 10")
                if self.bubbles_collected > self.best_bubbles:
                    self.best_bubbles = self.bubbles_collected
                    self.record_dirty = True
                if self.score > self.high_score:
                    self.high_score = self.score
                    self.record_dirty = True
                self._check_mission()

        for boost in self.score_boosts[:]:
            if self._circle_hit(self.bird.x, self.bird.y, BIRD_RADIUS, boost.x, boost.y, boost.radius):
                self.score_boosts.remove(boost)
                self.score_boost_timer = max(self.score_boost_timer, 6.0)
                self._burst(boost.x, boost.y, 12, BOOST_COLOR)
                self._unlock_achievement("DOUBLE SCORE")
                self.toast_text = "DOUBLE SCORE"
                self.toast_timer = 1.4

        for magnet in self.magnets[:]:
            if self._circle_hit(self.bird.x, self.bird.y, BIRD_RADIUS, magnet.x, magnet.y, magnet.radius):
                self.magnets.remove(magnet)
                self.magnet_timer = max(self.magnet_timer, 6.5)
                self._burst(magnet.x, magnet.y, 12, MAGNET_COLOR)
                self._unlock_achievement("MAGNET MODE")
                self.toast_text = "MAGNET ON"
                self.toast_timer = 1.4

        if self.invuln_timer <= 0:
            bird_rect = self.bird.rect
            ground_top = HEIGHT - GROUND_HEIGHT
            boundary_hit = bird_rect.top <= 0 or bird_rect.bottom >= ground_top
            pipe_hit = self._collides_pipe(bird_rect)
            ring_hit = self._collides_ring(self.bird.x, self.bird.y, BIRD_RADIUS)
            if (pipe_hit or ring_hit) and self.shield_active_timer > 0:
                self.shield_active_timer = 0.0
                self.invuln_timer = 0.55
                self.toast_text = "SHIELD BREAK"
                self.toast_timer = 1.0
            elif boundary_hit or pipe_hit or ring_hit:
                self._handle_hit()

    def _draw_cloud(self, x: float, y: float, size: float) -> None:
        s = int(size)
        cx = int(x)
        cy = int(y)
        color = (247, 252, 255)
        pygame.draw.circle(self.screen, color, (cx, cy), s)
        pygame.draw.circle(self.screen, color, (cx + s, cy + 4), int(s * 0.8))
        pygame.draw.circle(self.screen, color, (cx - s, cy + 6), int(s * 0.7))

    def _draw_pipes(self) -> None:
        for pipe in self.pipes:
            top = pipe.top_rect
            bottom = pipe.bottom_rect
            pygame.draw.rect(self.screen, PIPE_COLOR, top, border_radius=10)
            pygame.draw.rect(self.screen, PIPE_EDGE, top, 5, border_radius=10)
            pygame.draw.rect(self.screen, PIPE_COLOR, bottom, border_radius=10)
            pygame.draw.rect(self.screen, PIPE_EDGE, bottom, 5, border_radius=10)
            cap_h = 22
            top_cap = pygame.Rect(int(pipe.x - 7), top.bottom - cap_h, PIPE_WIDTH + 14, cap_h)
            bot_cap = pygame.Rect(int(pipe.x - 7), bottom.top, PIPE_WIDTH + 14, cap_h)
            pygame.draw.rect(self.screen, PIPE_COLOR, top_cap, border_radius=8)
            pygame.draw.rect(self.screen, PIPE_EDGE, top_cap, 4, border_radius=8)
            pygame.draw.rect(self.screen, PIPE_COLOR, bot_cap, border_radius=8)
            pygame.draw.rect(self.screen, PIPE_EDGE, bot_cap, 4, border_radius=8)

    def _draw_rings(self) -> None:
        for ring in self.rings:
            center = (int(ring.x), int(ring.y))
            pygame.draw.circle(self.screen, RING_COLOR, center, int(ring.radius), width=int(ring.thickness))
            pygame.draw.circle(self.screen, RING_EDGE, center, int(ring.radius), width=2)

    def _draw_coins(self) -> None:
        for coin in self.coins:
            center = (int(coin.x), int(coin.y))
            pygame.draw.circle(self.screen, COIN_COLOR, center, int(coin.radius))
            pygame.draw.circle(self.screen, COIN_INNER, center, int(coin.radius * 0.55))
            pygame.draw.circle(self.screen, (189, 134, 37), center, int(coin.radius), width=2)

    def _draw_shields(self) -> None:
        for shield in self.shields:
            center = (int(shield.x), int(shield.y))
            pulse = int(2 + abs(math.sin(self.elapsed * 4 + shield.phase)) * 2)
            pygame.draw.circle(self.screen, SHIELD_COLOR, center, int(shield.radius))
            pygame.draw.circle(self.screen, SHIELD_EDGE, center, int(shield.radius), width=2)
            pygame.draw.circle(self.screen, (190, 241, 255), center, int(shield.radius * 0.45), width=pulse)

    def _draw_life_powers(self) -> None:
        for life in self.life_powers:
            size = int(life.radius * 0.78)
            x = int(life.x - size)
            y = int(life.y - size)
            pygame.draw.circle(self.screen, LIFE_COLOR, (x + size // 2, y + size // 2), size // 2)
            pygame.draw.circle(self.screen, LIFE_COLOR, (x + size + size // 2, y + size // 2), size // 2)
            pygame.draw.polygon(
                self.screen,
                LIFE_COLOR,
                [(x, y + size // 2), (x + size * 2, y + size // 2), (x + size, y + size * 2)],
            )
            pygame.draw.circle(self.screen, LIFE_EDGE, (int(life.x), int(life.y)), int(life.radius), width=2)

    def _draw_bubbles(self) -> None:
        for bubble in self.bubbles:
            center = (int(bubble.x), int(bubble.y))
            bubble_surface = pygame.Surface((int(bubble.radius * 3), int(bubble.radius * 3)), pygame.SRCALPHA)
            local_center = (bubble_surface.get_width() // 2, bubble_surface.get_height() // 2)
            pygame.draw.circle(bubble_surface, (*BUBBLE_COLOR, 92), local_center, int(bubble.radius))
            pygame.draw.circle(bubble_surface, (*BUBBLE_EDGE, 150), local_center, int(bubble.radius), width=2)
            pygame.draw.circle(
                bubble_surface,
                (255, 255, 255, 180),
                (local_center[0] - int(bubble.radius * 0.32), local_center[1] - int(bubble.radius * 0.35)),
                max(2, int(bubble.radius * 0.22)),
            )
            self.screen.blit(
                bubble_surface,
                (center[0] - local_center[0], center[1] - local_center[1]),
            )

    def _draw_score_boosts(self) -> None:
        for boost in self.score_boosts:
            cx = int(boost.x)
            cy = int(boost.y)
            points = []
            for index in range(10):
                angle = -math.pi / 2 + index * math.pi / 5 + self.elapsed * 1.5
                radius = boost.radius if index % 2 == 0 else boost.radius * 0.48
                points.append((cx + math.cos(angle) * radius, cy + math.sin(angle) * radius))
            pygame.draw.polygon(self.screen, BOOST_COLOR, points)
            pygame.draw.polygon(self.screen, BOOST_EDGE, points, width=2)

    def _draw_magnets(self) -> None:
        for magnet in self.magnets:
            cx = int(magnet.x)
            cy = int(magnet.y)
            pygame.draw.circle(self.screen, MAGNET_COLOR, (cx, cy), int(magnet.radius))
            pygame.draw.circle(self.screen, MAGNET_EDGE, (cx, cy), int(magnet.radius), width=2)
            pygame.draw.rect(self.screen, (245, 248, 252), (cx - 9, cy - 4, 18, 8), border_radius=3)
            pygame.draw.rect(self.screen, MAGNET_EDGE, (cx - 11, cy - 9, 7, 7), border_radius=2)
            pygame.draw.rect(self.screen, MAGNET_EDGE, (cx + 4, cy - 9, 7, 7), border_radius=2)

    def _draw_particles(self) -> None:
        for particle in self.particles:
            alpha = max(0.0, min(1.0, particle.life / 0.68))
            color = tuple(int(value * alpha + 255 * (1 - alpha)) for value in particle.color)
            pygame.draw.circle(self.screen, color, (int(particle.x), int(particle.y)), max(1, int(particle.radius)))

    def _draw_ground(self) -> None:
        ground_top = HEIGHT - GROUND_HEIGHT
        pygame.draw.rect(self.screen, GROUND_COLOR, (0, ground_top, WIDTH, GROUND_HEIGHT))
        pygame.draw.rect(self.screen, GROUND_TOP, (0, ground_top, WIDTH, 9))
        tile_w = 46
        offset = int(self.ground_offset) % tile_w
        x = -offset - tile_w
        while x < WIDTH + tile_w:
            pygame.draw.rect(self.screen, GROUND_SHADE, (x, ground_top + 26, 24, 28), border_radius=6)
            pygame.draw.rect(self.screen, GROUND_SHADE, (x + 24, ground_top + 62, 20, 24), border_radius=6)
            x += tile_w

    def _draw_bird(self) -> None:
        cx = int(self.bird.x)
        cy = int(self.bird.y)
        body_w = 42
        body_h = 30
        skin = self._active_skin()
        bird_surface = pygame.Surface((70, 70), pygame.SRCALPHA)
        pygame.draw.ellipse(
            bird_surface,
            skin["body"],
            pygame.Rect(14, 18, body_w, body_h),
        )
        wing_offset = math.sin(pygame.time.get_ticks() * 0.018) * 3
        pygame.draw.ellipse(
            bird_surface,
            skin["wing"],
            pygame.Rect(20, int(28 + wing_offset), 20, 14),
        )
        pygame.draw.polygon(
            bird_surface,
            skin["beak"],
            [(54, 30), (66, 35), (54, 40)],
        )
        pygame.draw.circle(bird_surface, (255, 255, 255), (40, 28), 5)
        pygame.draw.circle(bird_surface, (40, 40, 40), (41, 28), 2)
        rotated = pygame.transform.rotate(bird_surface, -self.bird.tilt)
        rect = rotated.get_rect(center=(cx, cy))
        self.screen.blit(rotated, rect)
        if self.shield_active_timer > 0:
            pulse = 3 + int(abs(math.sin(self.elapsed * 10)) * 2)
            pygame.draw.circle(self.screen, (78, 206, 246), (cx, cy), BIRD_RADIUS + 9, width=pulse)

    def _draw_skin_preview(self, skin: dict, cx: int, cy: int, size: int) -> None:
        preview = pygame.Surface((size * 3, size * 3), pygame.SRCALPHA)
        body_rect = pygame.Rect(size // 2, size, int(size * 1.8), int(size * 1.25))
        pygame.draw.ellipse(preview, skin["body"], body_rect)
        pygame.draw.ellipse(
            preview,
            skin["wing"],
            pygame.Rect(int(size * 0.82), int(size * 1.35), int(size * 0.85), int(size * 0.52)),
        )
        pygame.draw.polygon(
            preview,
            skin["beak"],
            [
                (int(size * 2.2), int(size * 1.35)),
                (int(size * 2.72), int(size * 1.55)),
                (int(size * 2.2), int(size * 1.75)),
            ],
        )
        pygame.draw.circle(preview, (255, 255, 255), (int(size * 1.72), int(size * 1.25)), max(3, size // 5))
        pygame.draw.circle(preview, (38, 38, 38), (int(size * 1.76), int(size * 1.25)), max(1, size // 11))
        rect = preview.get_rect(center=(cx, cy))
        self.screen.blit(preview, rect)

    def _draw_heart(self, x: int, y: int, size: int, filled: bool) -> None:
        if filled:
            color = (228, 72, 92)
            pygame.draw.circle(self.screen, color, (x + size // 2, y + size // 2), size // 2)
            pygame.draw.circle(self.screen, color, (x + size + size // 2, y + size // 2), size // 2)
            pygame.draw.polygon(
                self.screen,
                color,
                [(x, y + size // 2), (x + size * 2, y + size // 2), (x + size, y + size * 2)],
            )
        else:
            color = (145, 155, 166)
            pygame.draw.circle(self.screen, color, (x + size // 2, y + size // 2), size // 2, width=2)
            pygame.draw.circle(self.screen, color, (x + size + size // 2, y + size // 2), size // 2, width=2)
            pygame.draw.polygon(
                self.screen,
                color,
                [(x, y + size // 2), (x + size * 2, y + size // 2), (x + size, y + size * 2)],
                width=2,
            )

    def _draw_hud(self) -> None:
        scale = int(max(7, min(11, 8 + self.score_flash * 8)))
        self._draw_text(str(self.score), WIDTH // 2, 70, scale, TEXT_COLOR, center=True)

        heart_size = 12
        for index in range(MAX_LIVES):
            self._draw_heart(20 + index * 30, 16, heart_size, index < self.lives)
        self._draw_text(f"COINS {self.coins_collected}", 20, 56, 2, (39, 64, 84), center=False)
        self._draw_text(f"BUBBLES {self.bubbles_collected}", 20, 82, 2, (39, 64, 84), center=False)
        if self.shield_active_timer > 0:
            shield_left = int(math.ceil(self.shield_active_timer))
            self._draw_text(f"SHIELD {shield_left}", 20, 108, 2, (24, 116, 154), center=False)
        if self.score_boost_timer > 0:
            boost_left = int(math.ceil(self.score_boost_timer))
            self._draw_text(f"X2 {boost_left}", 20, 134, 2, (86, 51, 157), center=False)
        if self.magnet_timer > 0:
            magnet_left = int(math.ceil(self.magnet_timer))
            self._draw_text(f"MAGNET {magnet_left}", 20, 160, 2, (142, 52, 67), center=False)

        mission_progress = self._mission_progress()
        mission_color = (37, 126, 86) if self.mission_complete else (55, 90, 111)
        self._draw_text("MISSION", WIDTH // 2, 122, 2, mission_color, center=True)
        self._draw_text(f"{self.mission_text} {mission_progress} {self.mission_goal}", WIDTH // 2, 148, 2, mission_color, center=True)

        level_text = f"LVL {self._difficulty_level()}"
        level_width, _ = self._measure_text(level_text, 2)
        self._draw_text(level_text, WIDTH - level_width - 14, 40, 2, (38, 92, 130), center=False)

    def _draw_start(self) -> None:
        self._draw_text("FLAPPY SKY", WIDTH // 2, 156, 8, TEXT_COLOR, center=True)
        self._draw_text("PRESS SPACE TO START", WIDTH // 2, 226, 4, TEXT_COLOR, center=True)
        self._draw_text("UP SPACE FLAP   P PAUSE   M MARKET", WIDTH // 2, 264, 2, TEXT_COLOR, center=True)
        self._draw_text("COINS BUBBLES EXTRA LIFE SHIELD X2", WIDTH // 2, 316, 2, (34, 71, 96), center=True)
        self._draw_text("MOVING WALLS RINGS FINAL LEVELS", WIDTH // 2, 342, 2, (34, 71, 96), center=True)
        self._draw_text(f"BEST SCORE: {self.high_score}", WIDTH // 2, 388, 3, TEXT_COLOR, center=True)
        self._draw_text(f"BEST COINS: {self.best_coins}", WIDTH // 2, 422, 3, TEXT_COLOR, center=True)
        self._draw_text(f"BEST BUBBLES: {self.best_bubbles}", WIDTH // 2, 456, 3, TEXT_COLOR, center=True)
        self._draw_text(f"WALLET: {self.total_coins}", WIDTH // 2, 496, 3, (55, 90, 111), center=True)
        self._draw_text(f"MISSIONS: {self.total_missions}", WIDTH // 2, 532, 3, (55, 90, 111), center=True)

    def _draw_market(self) -> None:
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((236, 249, 255, 132))
        self.screen.blit(overlay, (0, 0))
        panel = pygame.Rect(42, 118, WIDTH - 84, 438)
        pygame.draw.rect(self.screen, (250, 253, 255), panel, border_radius=18)
        pygame.draw.rect(self.screen, (176, 210, 228), panel, 3, border_radius=18)

        skin = SKINS[self.market_index]
        skin_id = skin["id"]
        owned = skin_id in self.unlocked_skins
        selected = skin_id == self.selected_skin

        self._draw_text("SKIN MARKET", WIDTH // 2, 158, 5, TEXT_COLOR, center=True)
        self._draw_text(f"WALLET: {self.total_coins}", WIDTH // 2, 203, 3, (48, 83, 105), center=True)
        self._draw_skin_preview(skin, WIDTH // 2, 295, 46)
        self._draw_text("<", 96, 296, 6, (55, 90, 111), center=True)
        self._draw_text(">", WIDTH - 96, 296, 6, (55, 90, 111), center=True)
        self._draw_text(skin["name"], WIDTH // 2, 390, 5, TEXT_COLOR, center=True)

        if selected:
            status = "EQUIPPED"
            color = (37, 126, 86)
        elif owned:
            status = "OWNED PRESS ENTER"
            color = (37, 126, 86)
        else:
            status = f"COST {skin['cost']} COINS"
            color = (147, 76, 51)

        self._draw_text(status, WIDTH // 2, 438, 3, color, center=True)
        self._draw_text("LEFT RIGHT CHOOSE", WIDTH // 2, 492, 2, (54, 78, 96), center=True)
        self._draw_text("ENTER BUY EQUIP   M BACK", WIDTH // 2, 520, 2, (54, 78, 96), center=True)

    def _draw_paused(self) -> None:
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((11, 26, 41, 120))
        self.screen.blit(overlay, (0, 0))
        self._draw_text("PAUSED", WIDTH // 2, HEIGHT // 2 - 24, 6, (250, 250, 250), center=True)
        self._draw_text("PRESS P TO CONTINUE", WIDTH // 2, HEIGHT // 2 + 24, 3, (245, 245, 245), center=True)

    def _draw_revive(self) -> None:
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((245, 135, 54, 78))
        self.screen.blit(overlay, (0, 0))
        self._draw_text("REVIVE", WIDTH // 2, HEIGHT // 2 - 16, 6, (255, 255, 255), center=True)
        self._draw_text(f"LIVES: {self.lives}", WIDTH // 2, HEIGHT // 2 + 28, 4, (255, 255, 255), center=True)

    def _draw_game_over(self) -> None:
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((12, 29, 44, 135))
        self.screen.blit(overlay, (0, 0))
        panel = pygame.Rect(44, 144, WIDTH - 88, 378)
        pygame.draw.rect(self.screen, (246, 249, 252), panel, border_radius=18)
        pygame.draw.rect(self.screen, (204, 218, 228), panel, 3, border_radius=18)
        self._draw_text("GAME OVER", WIDTH // 2, 190, 5, (33, 52, 70), center=True)
        self._draw_text(f"SCORE: {self.score}", WIDTH // 2, 238, 4, (33, 52, 70), center=True)
        self._draw_text(f"BEST SCORE: {self.high_score}", WIDTH // 2, 278, 3, (33, 52, 70), center=True)
        self._draw_text(f"COINS: {self.coins_collected}", WIDTH // 2, 314, 3, (33, 52, 70), center=True)
        self._draw_text(f"BEST COINS: {self.best_coins}", WIDTH // 2, 350, 3, (33, 52, 70), center=True)
        self._draw_text(f"BUBBLES: {self.bubbles_collected}", WIDTH // 2, 386, 3, (33, 52, 70), center=True)
        self._draw_text(f"BEST BUBBLES: {self.best_bubbles}", WIDTH // 2, 422, 3, (33, 52, 70), center=True)
        self._draw_text(f"MISSIONS: {self.total_missions}", WIDTH // 2, 456, 3, (33, 52, 70), center=True)
        self._draw_text("R SPACE RESTART   M MARKET", WIDTH // 2, 492, 2, (54, 78, 96), center=True)

    def _draw_toast(self) -> None:
        if self.toast_timer <= 0 or not self.toast_text:
            return
        scale = 3
        width, height = self._measure_text(self.toast_text, scale)
        panel_w = width + 24
        panel_h = height + 20
        x = (WIDTH - panel_w) // 2
        y = 110
        toast_surface = pygame.Surface((panel_w, panel_h), pygame.SRCALPHA)
        alpha = int(120 + min(110, self.toast_timer * 65))
        pygame.draw.rect(toast_surface, (19, 44, 62, alpha), (0, 0, panel_w, panel_h), border_radius=10)
        self.screen.blit(toast_surface, (x, y))
        self._draw_text(self.toast_text, WIDTH // 2, y + panel_h // 2, scale, (246, 252, 255), center=True)

    def _draw_signature(self) -> None:
        text = "emrelutfi.com"
        scale = 2
        width, _ = self._measure_text(text, scale)
        x = WIDTH - width - 14
        y = 14
        self._draw_text(text, x, y, scale, (38, 92, 130), center=False)

    def draw(self) -> None:
        self.screen.blit(self.background, (0, 0))
        for cloud in self.clouds:
            self._draw_cloud(cloud["x"], cloud["y"], cloud["size"])
        self._draw_pipes()
        self._draw_rings()
        self._draw_coins()
        self._draw_shields()
        self._draw_life_powers()
        self._draw_bubbles()
        self._draw_score_boosts()
        self._draw_magnets()
        self._draw_ground()
        self._draw_bird()
        self._draw_particles()

        if self.state in ("PLAYING", "PAUSED", "REVIVE", "GAME_OVER"):
            self._draw_hud()
        if self.state == "START":
            self._draw_start()
        if self.state == "MARKET":
            self._draw_market()
        if self.state == "PAUSED":
            self._draw_paused()
        if self.state == "REVIVE":
            self._draw_revive()
        if self.state == "GAME_OVER":
            self._draw_game_over()
        self._draw_signature()
        self._draw_toast()

        pygame.display.flip()

    def run(self) -> None:
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0
            for event in pygame.event.get():
                self.handle_event(event)
            self.update(dt)
            self.draw()
        if self.record_dirty:
            self._save_records()
            self.record_dirty = False
        pygame.quit()


def run() -> None:
    FlappyGame().run()
