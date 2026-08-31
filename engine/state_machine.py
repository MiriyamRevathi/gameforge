"""
GameForge Hierarchical Finite State Machine (HFSM) Module.
Manages state transitions for game loops, UI views, and AI behaviors.
"""

from typing import Any, Callable, Dict, Optional


class State:
    """Abstract State representation."""

    def __init__(self, name: str) -> None:
        self.name: str = name

    def on_enter(self, payload: Optional[Dict[str, Any]] = None) -> None:
        """Executed when state is entered."""
        pass

    def on_update(self, delta_time: float) -> None:
        """Executed on frame update."""
        pass

    def on_exit(self) -> None:
        """Executed when exiting state."""
        pass


class StateMachine:
    """Finite State Machine manager."""

    def __init__(self) -> None:
        self.states: Dict[str, State] = {}
        self.current_state: Optional[State] = None
        self.previous_state: Optional[State] = None

    def register_state(self, state: State) -> None:
        """Register a state object with the state machine."""
        self.states[state.name] = state

    def change_state(self, state_name: str, payload: Optional[Dict[str, Any]] = None) -> bool:
        """Transition to new state by name."""
        if state_name not in self.states:
            return False

        if self.current_state:
            self.current_state.on_exit()

        self.previous_state = self.current_state
        self.current_state = self.states[state_name]
        self.current_state.on_enter(payload)
        return True

    def update(self, delta_time: float) -> None:
        """Update current active state."""
        if self.current_state:
            self.current_state.on_update(delta_time)

    def get_current_state_name(self) -> str:
        """Get name of current state."""
        return self.current_state.name if self.current_state else "None"
