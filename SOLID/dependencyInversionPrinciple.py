'''
Docstring for SOLID.dependencyInversionPrinciple
"High-level modules should not depend on low-level modules. Both should depend on abstractions. Abstractions should not depend on details.
 Details should depend on abstractions."

'''


'''
Netflix uses various recommendation strategies:

Recently Added: Shows/movies recently added to the catalog
Trending Now: Based on what's currently popular
Genre-Based: What you've watched and liked before

Now let's see how Netflix might (badly) and should (correctly) implements this using the Dependency Inversion Principle.
Without DIP — Tightly Coupled Code
'''
# Class implementing the recommendations based on recently added
class RecentlyAdded:
    # Method to get the recommendations
    def getRecommendations(self):
        print("Showing recently added content...")

# Class implementing the overall Recommendation Engine
class RecommendationEngine:
    def __init__(self):
        self.recommender = RecentlyAdded()

    def recommend(self):
        self.recommender.getRecommendations()


# With DIP — Using Abstraction
from abc import ABC, abstractmethod

# Interface provided for classes to implement different recommendation strategies
class RecommendationStrategy(ABC):
    @abstractmethod
    def getRecommendations(self):
        pass

# Class implementing recommendations based on recently added
class RecentlyAdded(RecommendationStrategy):
    def getRecommendations(self):
        print("Showing recently added content...")

# Class implementing recommendations based on trending now
class TrendingNow(RecommendationStrategy):
    def getRecommendations(self):
        print("Showing trending content...")

# Class implementing recommendations based on Genre
class GenreBased(RecommendationStrategy):
    def getRecommendations(self):
        print("Showing content based on your favorite genres...")

# Class implementing the Recommendation Engine (High - level module)
class RecommendationEngine:
    def __init__(self, strategy: RecommendationStrategy):
        self.strategy = strategy

    def recommend(self):
        self.strategy.getRecommendations()

# Main driver code
if __name__ == "__main__":
    strategy = TrendingNow()  # could also be RecentlyAdded or GenreBased
    engine = RecommendationEngine(strategy)
    engine.recommend()


# Easier Switching between Strategies at Runtime

from abc import ABC, abstractmethod

# Interface provided for classes to implement different recommendation strategies
class RecommendationStrategy(ABC):
    @abstractmethod
    def getRecommendations(self):
        pass

# Class implementing recommendations based on recently added
class RecentlyAdded(RecommendationStrategy):
    def getRecommendations(self):
        print("Showing recently added content...")

# Class implementing recommendations based on trending now
class TrendingNow(RecommendationStrategy):
    def getRecommendations(self):
        print("Showing trending content...")

# Class implementing recommendations based on Genre
class GenreBased(RecommendationStrategy):
    def getRecommendations(self):
        print("Showing content based on your favorite genres...")

# Class implementing the Recommendation Engine (High - level module)
class RecommendationEngine:
    def __init__(self, strategy: RecommendationStrategy):
        self.strategy = strategy

    def recommend(self):
        self.strategy.getRecommendations()

# Main driver code
if __name__ == "__main__":
    engine = RecommendationEngine(GenreBased())
    engine.recommend()
