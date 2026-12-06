from collections import defaultdict


class MemoryService:

    def __init__(self):
        self._conversations = defaultdict(list)


    def get_history(self, session_id):
        if session_id in self._conversations:
            return self._conversations[session_id]
        return []

    def save_history(self, messages:[], session_id:str):
        self._conversations[session_id].extend(messages)