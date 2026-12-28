"""Main view for multitab example."""

from nova.mvvm.trame_binding import TrameBinding
from nova.trame import ThemedApp
from nova.trame.view.components import TabHelper
from trame.widgets import client
from trame.widgets import vuetify3 as vuetify

from ..model import InputModel, StatsModel
from ..view_model import InputViewModel, MainViewModel, StatsViewModel
from .input import InputTab
from .stats import StatsTab


class App(ThemedApp):
    """Main view for multitab example."""

    def __init__(self) -> None:
        super().__init__()

        self.create_vm()
        self.main_vm.view_state_bind.connect("view_state")
        self.input_vm.inputs_bind.connect("inputs")
        self.stats_vm.stats_bind.connect("stats")

        self.input_vm.update_stats()

        self.create_ui()

    def create_ui(self) -> None:
        with super().create_ui():
            TabHelper(
                [{"name": "Input", "content": InputTab}, {"name": "Statistics", "content": StatsTab}],
                v_model="view_state.active_tab",
                use_app_layout=True,
                classes="pl-4",
            )

    def create_vm(self) -> None:
        binding = TrameBinding(self.state)

        self.main_vm = MainViewModel(binding)
        input_model = InputModel()
        self.input_vm = InputViewModel(input_model, binding)
        stats_model = StatsModel()
        self.stats_vm = StatsViewModel(stats_model, binding)
