"""
GameForge Event Bus & Event Dispatcher Module.
Enables decoupled event publish-subscribe communication across game systems.
"""

from typing import Any, Callable, Dict, List, Optional


class EventDispatcher:
    """Central event bus for sub-system event notification."""

    def __init__(self) -> None:
        self._listeners: Dict[str, List[Callable[[Dict[str, Any]], None]]] = {}

    def subscribe(self, event_name: str, listener: Callable[[Dict[str, Any]], None]) -> None:
        """Subscribe listener callback to event name."""
        if event_name not in self._listeners:
            self._listeners[event_name] = []
        if listener not in self._listeners[event_name]:
            self._listeners[event_name].append(listener)

    def unsubscribe(self, event_name: str, listener: Callable[[Dict[str, Any]], None]) -> None:
        """Unsubscribe listener callback from event name."""
        if event_name in self._listeners and listener in self._listeners[event_name]:
            self._listeners[event_name].remove(listener)

    def dispatch(self, event_name: str, payload: Optional[Dict[str, Any]] = None) -> None:
        """Dispatch event payload to all registered listeners."""
        data = payload if payload is not None else {}
        if event_name in self._listeners:
            for callback in self._listeners[event_name]:
                try:
                    callback(data)
                except Exception as err:
                    from utils.logging_utils import GameLogger
                    GameLogger.error(f"Error handling event '{event_name}': {str(err)}", category="EVENT_DISPATCHER")

    def clear(self) -> None:
        """Clear all event subscriptions."""
        self._listeners.clear()
