from __future__ import annotations

import numpy as np
from mesa import Model
from mesa.space import MultiGrid
from mesa.time import RandomActivation
from mesa.datacollection import DataCollector

from agents import Brand, Consumer


class FashionBrandModel(Model):
    """
    Simulates the lifecycle of a luxury fashion brand.

    Consumers sit on a grid and update their brand-belief based on direct
    purchase experience and the beliefs of their neighbours.  The brand
    decays actual quality each step while cutting price more slowly.
    The question: how long does perceived prestige lag behind reality,
    and what triggers the collapse?
    """

    def __init__(
        self,
        n_consumers: int = 100,
        grid_size: int = 10,
        initial_quality: float = 1.0,
        initial_price: float = 80.0,
        quality_decay_per_step: float = 0.02,
        price_decay_per_step: float = 0.005,
        seed: int = None,
    ):
        super().__init__()
        if seed is not None:
            self.random.seed(seed)
        self.quality_decay = quality_decay_per_step
        self.price_decay = price_decay_per_step

        self.schedule = RandomActivation(self)
        self.grid = MultiGrid(grid_size, grid_size, torus=True)

        # Brand is a scheduler-only agent (no grid position)
        self.brand = Brand(self.next_id(), self, initial_quality, initial_price)
        self.schedule.add(self.brand)

        rng = np.random.default_rng(seed)
        for _ in range(n_consumers):
            wealth = float(np.clip(rng.normal(100, 20), 10, None))
            network_weight = float(rng.uniform(0.1, 0.5))
            consumer = Consumer(self.next_id(), self, wealth=wealth, network_weight=network_weight)
            x = int(rng.integers(0, grid_size))
            y = int(rng.integers(0, grid_size))
            self.grid.place_agent(consumer, (x, y))
            self.schedule.add(consumer)

        self.datacollector = DataCollector(
            model_reporters={
                "Actual Quality": lambda m: m.brand.actual_quality,
                "Price": lambda m: m.brand.price,
                "Avg Brand Belief": lambda m: np.mean(
                    [a.brand_belief for a in m.schedule.agents if isinstance(a, Consumer)]
                ),
                "Revenue": lambda m: m.brand.revenue,
                "Buyers": lambda m: sum(
                    1 for a in m.schedule.agents
                    if isinstance(a, Consumer) and a.purchased_this_step
                ),
            }
        )

    def step(self):
        self.datacollector.collect(self)
        self.schedule.step()
        self.brand.actual_quality = max(0.0, self.brand.actual_quality - self.quality_decay)
        self.brand.price = max(0.0, self.brand.price * (1 - self.price_decay))
