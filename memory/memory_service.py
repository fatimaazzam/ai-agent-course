class MemoryService:

    def __init__(self):
        self._history = []


    def get_history(self):
        return self._history

    def save_history(self, message):
        self._history.extend(message)