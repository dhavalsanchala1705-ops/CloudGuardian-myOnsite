class BaseScanner:
    def scan(self):
        raise NotImplementedError("Scan method must be implemented by subclasses.")

    def normalize_violation(self, violation):
        raise NotImplementedError("Normalize violation method must be implemented by subclasses.")