class BaseRemediation:
    def __init__(self, resource):
        self.resource = resource

    def apply(self):
        raise NotImplementedError("Subclasses should implement this method.")

    def verify(self):
        raise NotImplementedError("Subclasses should implement this method.")

    def rollback(self):
        raise NotImplementedError("Subclasses should implement this method.")