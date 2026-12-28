"""View for background worker example."""

from nova.trame import ThemedApp
from nova.trame.view.components import BackgroundWorker
from nova.trame.view.layouts import VBoxLayout
from trame.widgets import vuetify3 as vuetify

from examples.background_worker.view_model import ViewModel


class App(ThemedApp):
    """View for background worker example."""

    def __init__(self) -> None:
        super().__init__()

        self.create_vm()
        self.create_ui()

    def create_ui(self) -> None:
        with super().create_ui() as layout:
            with layout.content:
                with VBoxLayout(gap="0.5em", halign="center", valign="center", stretch=True):
                    vuetify.VBtn(
                        "Start the Background Worker.",
                        click=BackgroundWorker(self.view_model.do_work, cancellable=True),
                    )

    def create_vm(self) -> None:
        self.view_model = ViewModel()
