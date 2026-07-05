import json
import os
from typing import List, Dict, Any, Optional
from app.config import HISTORY_FILE

class HistoryService:
    @staticmethod
    def _read_history_file() -> List[Dict[str, Any]]:
        """Reads the local history JSON file, returning an empty list if it doesn't exist or is corrupt."""
        if not os.path.exists(HISTORY_FILE):
            # Create parent folder if it doesn't exist
            os.makedirs(os.path.dirname(HISTORY_FILE), exist_ok=True)
            with open(HISTORY_FILE, "w") as f:
                json.dump([], f)
            return []
        
        try:
            with open(HISTORY_FILE, "r") as f:
                data = json.load(f)
                if isinstance(data, list):
                    return data
                return []
        except Exception:
            return []

    @staticmethod
    def _write_history_file(data: List[Dict[str, Any]]) -> bool:
        """Writes the history list to the local JSON file."""
        try:
            os.makedirs(os.path.dirname(HISTORY_FILE), exist_ok=True)
            with open(HISTORY_FILE, "w") as f:
                json.dump(data, f, indent=4)
            return True
        except Exception:
            return False

    @classmethod
    def get_all(cls) -> List[Dict[str, Any]]:
        """Returns all history items, sorted by date/time (most recent first)."""
        history = cls._read_history_file()
        # Sort by created_at or fallback date
        return sorted(history, key=lambda x: x.get("created_at", ""), reverse=True)

    @classmethod
    def get_by_id(cls, item_id: str) -> Optional[Dict[str, Any]]:
        """Finds and returns a history item by its ID."""
        history = cls._read_history_file()
        for item in history:
            if item.get("id") == item_id:
                return item
        return None

    @classmethod
    def add_item(cls, item: Dict[str, Any]) -> bool:
        """Appends a new diagnostic item to history."""
        history = cls._read_history_file()
        history.append(item)
        return cls._write_history_file(history)

    @classmethod
    def delete_item(cls, item_id: str) -> bool:
        """Removes a diagnostic item from history by ID."""
        history = cls._read_history_file()
        filtered_history = [x for x in history if x.get("id") != item_id]
        if len(filtered_history) == len(history):
            return False
        return cls._write_history_file(filtered_history)
