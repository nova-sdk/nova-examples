"""View for resizable layout example."""

from nova.trame import ThemedApp
from nova.trame.view.layouts import HBoxLayout, VBoxLayout
from trame.widgets import html


class App(ThemedApp):
    """View for resizable layout example."""

    def __init__(self) -> None:
        super().__init__()

        self.create_ui()

    def create_ui(self) -> None:
        with super().create_ui() as layout:
            with layout.content:
                # Setting resizable to True allows the user to drag the boundaries between the children of a layout.
                # GridLayout, DataSelector, and NeutronDataSelector also support this parameter.
                # The sizes chosen by the user only exist in the browser. You can't access them from Python, and they
                # will reset when the page is reloaded.
                with HBoxLayout(gap="0.5em", resizable=True, stretch=True):
                    # Since stretch is not set on html.Div, the sidebar starts with the width given here and then keeps
                    # whatever width the user chooses.
                    html.Div("Sidebar", classes="bg-primary pa-2", style="width: 200px;")

                    # Resizable layouts can be nested. Children with stretch=True share the available space in
                    # proportion to the sizes chosen by the user.
                    with VBoxLayout(gap="0.5em", resizable=True, stretch=True):
                        html.Div("Top", classes="bg-secondary pa-2", stretch=True)
                        html.Div("Bottom", classes="bg-secondary pa-2", stretch=True)
