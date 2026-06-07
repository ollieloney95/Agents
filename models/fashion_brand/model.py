import numpy as np
from mesa import Model
from mesa.space import MultiGrid
from mesa.datacollection import DataCollector

from agents import Brand, Consumer


class FashionBrandModel(Model):
    """
    Simulates the lifecycle of a luxury fashion brand.

    Consumers sit on a grid and update their brand-belief based on direct
    purchase experience and the beliefs of their neighbours.  The brand
    can degrade actual quality over time while maintaining (or slowly
    cutting) price.  The question: how long does perceived prestige lag
    behind reality, and what triggers the collapse?
    """

    def __init__(
        self,
        n_consumers: int = 100,
        grid_size: int = 10,
        initial_quality: float = 1.0,
        initial_price: float = 80.0,
        quality_decay_per_step: float = 0.02,   # how fast actual quality falls
        price_decay_per_step: float = 0.005,    # price falls more slowly
        seed: int | None = None,
    ):
        super().__init__(seed=seed)
        self.quality_decay = quality_decay_per_step
        self.price_decay = price_decay_per_step

        self.grid = MultiGrid(grid_size, grid_size, torus=True)

        # Place the brand (not on the grid — it's a global actor)
        self.brand = Brand(self, initial_quality, initial_price)

        # Place consumers randomly on the grid
        for _ in range(n_consumers):
            wealth = self.rng.normal(loc=100, scale=20)
            network_weight = self.rng.uniform(0.1, 0.5)
            consumer = Consumer(self, wealth=max(10.0, wealth), network_weight=network_weight)
            x = self.rng.integers(0, grid_size)
            y = self.rng.integers(0, grid_size)
            self.grid.place_agent(consumer, (x, y))

        self.datacollector = DataCollector(
            model_reporters={
                "Actual Quality": lambda m: m.brand.actual_quality,
                "Price": lambda m: m.brand.price,
                "Avg Brand Belief": lambda m: np.mean(
                    [a.brand_belief for a in m.agents if isinstance(a, Consumer)]
                ),
                "Revenue": lambda m: m.brand.revenue,
                "Buyers": lambda m: sum(
                    1 for a in m.agents if isinstance(a, Consumer) and a.purchased_this_step
                ),
            }
        )

    def step(self):
        self.datacollector.collect(self)

        # Consumers act first, then brand tallies revenue
        self.agents.do("step")

        # Brand degrades quality and price each step
        self.brand.actual_quality = max(0.0, self.brand.actual_quality - self.quality_decay)
        self.brand.price = max(0.0, self.brand.price - self.price_decay * self.brand.price)
