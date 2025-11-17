# Apartment.py

class Apartment:
    """
    An Apartment with attributes:
      - rent: int
      - metersFromUCSB: int
      - condition: str in {"bad", "average", "excellent"}
    Ordering (best -> worst):
      lower rent, then closer distance, then better condition
      (excellent > average > bad in 'goodness', but in sorting key we want
       excellent to come first, so we map to a smaller rank number).
    """

    __COND_RANK = {"excellent": 0, "average": 1, "bad": 2}

    def __init__(self, rent, metersFromUCSB, condition):
        self.rent = int(rent)
        self.metersFromUCSB = int(metersFromUCSB)
        self.condition = str(condition)

    # Getters
    def getRent(self):
        return self.rent

    def getMetersFromUCSB(self):
        return self.metersFromUCSB

    def getCondition(self):
        return self.condition

    # Details string (EXACT format; no trailing newline)
    def getApartmentDetails(self):
        return f"(Apartment) Rent: ${self.rent}, Distance From UCSB: {self.metersFromUCSB}m, Condition: {self.condition}"

    # --- Internal: tuple key used for comparisons (lower is 'better') ---
    def _key(self):
        cond_rank = Apartment.__COND_RANK[self.condition]
        return (self.rent, self.metersFromUCSB, cond_rank)

    def __lt__(self, other):
        if not isinstance(other, Apartment):
            return NotImplemented
        return self._key() < other._key()

    def __gt__(self, other):
        if not isinstance(other, Apartment):
            return NotImplemented
        return self._key() > other._key()

    def __eq__(self, other):
        if not isinstance(other, Apartment):
            return NotImplemented
        return self._key() == other._key()
