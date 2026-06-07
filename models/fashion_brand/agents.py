from mesa import Agent


class Consumer(Agent):
    """
    A consumer who holds a belief about the brand's prestige and decides
    whether to buy based on that belief relative to the current price.
    """

    def __init__(self, model, wealth: float, network_weight: float = 0.3):
        super().__init__(model)
        self.wealth = wealth
        # Belief in brand quality: 0.0 (worthless) to 1.0 (prestige)
        self.brand_belief = 1.0
        # How much this consumer weights neighbours' beliefs vs. direct experience
        self.network_weight = network_weight
        self.purchased_this_step = False

    def update_belief(self, direct_signal: float, neighbour_avg: float):
        """Blend direct experience and social signal to update brand belief."""
        self.brand_belief = (
            (1 - self.network_weight) * (self.brand_belief + direct_signal)
            + self.network_weight * neighbour_avg
        )
        self.brand_belief = max(0.0, min(1.0, self.brand_belief))

    def will_buy(self, price: float) -> bool:
        """Buy if perceived value (belief × wealth) exceeds price."""
        perceived_value = self.brand_belief * self.wealth
        return perceived_value >= price

    def step(self):
        brand = self.model.brand
        self.purchased_this_step = self.will_buy(brand.price)

        if self.purchased_this_step:
            # Direct experience: actual quality minus expectation
            experience_signal = (brand.actual_quality - self.brand_belief) * 0.1
        else:
            experience_signal = 0.0

        # Social signal: average belief of neighbours in the grid
        neighbours = self.model.grid.get_neighbors(self.pos, moore=True, include_center=False)
        if neighbours:
            neighbour_avg = sum(a.brand_belief for a in neighbours if isinstance(a, Consumer)) / len(neighbours)
        else:
            neighbour_avg = self.brand_belief

        self.update_belief(experience_signal, neighbour_avg)


class Brand(Agent):
    """
    The brand controls price and actual quality.  Each step it can
    expand volume (reducing quality) or hold.  It does not move on the grid.
    """

    def __init__(self, model, initial_quality: float = 1.0, initial_price: float = 80.0):
        super().__init__(model)
        self.actual_quality = initial_quality
        self.price = initial_price
        self.revenue = 0.0

    def step(self):
        consumers = [a for a in self.model.agents if isinstance(a, Consumer)]
        buyers = [c for c in consumers if c.purchased_this_step]
        self.revenue = len(buyers) * self.price
