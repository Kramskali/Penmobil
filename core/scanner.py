import abc

class BaseScanner(abc.ABC):
    """Base class for all scanning modules."""
    
    def __init__(self, target):
        self.target = target
        self.results = {}

    @abc.abstractmethod
    def run(self):
        """Execute the scan."""
        pass

    def get_results(self):
        """Return the results of the scan."""
        return self.results
