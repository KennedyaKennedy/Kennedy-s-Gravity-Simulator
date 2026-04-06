import math
from body import Body


class Presets:
    @staticmethod
    def solar_system():
        bodies = []
        sun = Body(x=0, y=0, vx=0, vy=0, mass=5000, name="Sun")
        bodies.append(sun)

        planets = [
            {"name": "Mercury", "dist": 80, "mass": 10, "color": (180, 180, 180)},
            {"name": "Venus", "dist": 120, "mass": 20, "color": (230, 180, 100)},
            {"name": "Earth", "dist": 170, "mass": 25, "color": (70, 130, 230)},
            {"name": "Mars", "dist": 230, "mass": 15, "color": (200, 80, 50)},
            {"name": "Jupiter", "dist": 350, "mass": 150, "color": (210, 170, 130)},
            {"name": "Saturn", "dist": 480, "mass": 100, "color": (220, 200, 150)},
            {"name": "Uranus", "dist": 600, "mass": 60, "color": (170, 220, 230)},
            {"name": "Neptune", "dist": 720, "mass": 55, "color": (60, 100, 220)},
        ]

        for p in planets:
            dist = p["dist"]
            mass = p["mass"]
            velocity = math.sqrt(5000 / dist)
            angle = 0
            bodies.append(
                Body(
                    x=dist * math.cos(angle),
                    y=dist * math.sin(angle),
                    vx=-velocity * math.sin(angle),
                    vy=velocity * math.cos(angle),
                    mass=mass,
                    color=p["color"],
                    name=p["name"],
                )
            )

        return bodies

    @staticmethod
    def binary_stars():
        bodies = []
        star1 = Body(
            x=-100, y=0, vx=0, vy=-3.5, mass=2000, name="Star A", color=(255, 200, 100)
        )
        star2 = Body(
            x=100, y=0, vx=0, vy=3.5, mass=2000, name="Star B", color=(150, 200, 255)
        )
        bodies.extend([star1, star2])

        planets = [
            {"dist": 300, "mass": 15, "color": (100, 200, 100)},
            {"dist": 400, "mass": 20, "color": (200, 100, 100)},
            {"dist": 520, "mass": 10, "color": (100, 100, 200)},
        ]

        for p in planets:
            dist = p["dist"]
            mass = p["mass"]
            velocity = math.sqrt(4000 / dist)
            bodies.append(
                Body(
                    x=dist,
                    y=0,
                    vx=0,
                    vy=velocity,
                    mass=mass,
                    color=p["color"],
                )
            )

        return bodies

    @staticmethod
    def figure8():
        bodies = []
        vx = 0.93240737 * 5
        vy = 0.86473146 * 5
        scale = 150

        bodies.append(
            Body(
                x=-scale,
                y=0,
                vx=vx,
                vy=vy,
                mass=1000,
                name="Body 1",
                color=(255, 100, 100),
            )
        )
        bodies.append(
            Body(
                x=scale,
                y=0,
                vx=vx,
                vy=vy,
                mass=1000,
                name="Body 2",
                color=(100, 255, 100),
            )
        )
        bodies.append(
            Body(
                x=0,
                y=0,
                vx=-2 * vx,
                vy=-2 * vy,
                mass=1000,
                name="Body 3",
                color=(100, 100, 255),
            )
        )

        return bodies

    @staticmethod
    def random_cluster(count=50, spread=400, mass_range=(10, 100)):
        import random

        bodies = []
        center_mass = 3000
        bodies.append(
            Body(
                x=0,
                y=0,
                vx=0,
                vy=0,
                mass=center_mass,
                name="Center",
                color=(255, 240, 200),
            )
        )

        for _ in range(count):
            angle = random.uniform(0, 2 * math.pi)
            dist = random.uniform(100, spread)
            x = dist * math.cos(angle)
            y = dist * math.sin(angle)
            mass = random.uniform(*mass_range)
            velocity = math.sqrt(center_mass / dist) * random.uniform(0.8, 1.2)

            bodies.append(
                Body(
                    x=x,
                    y=y,
                    vx=-velocity * math.sin(angle),
                    vy=velocity * math.cos(angle),
                    mass=mass,
                )
            )

        return bodies

    @staticmethod
    def slingshot():
        bodies = []
        star = Body(x=0, y=0, vx=0, vy=0, mass=3000, name="Star", color=(255, 220, 100))
        bodies.append(star)

        planet = Body(
            x=200,
            y=0,
            vx=0,
            vy=math.sqrt(3000 / 200),
            mass=50,
            name="Planet",
            color=(100, 180, 255),
        )
        bodies.append(planet)

        comet = Body(
            x=-500, y=300, vx=4, vy=-1, mass=5, name="Comet", color=(200, 200, 255)
        )
        bodies.append(comet)

        return bodies

    @staticmethod
    def get_all():
        return {
            "Solar System": Presets.solar_system,
            "Binary Stars": Presets.binary_stars,
            "Figure-8": Presets.figure8,
            "Random Cluster": Presets.random_cluster,
            "Slingshot": Presets.slingshot,
        }
