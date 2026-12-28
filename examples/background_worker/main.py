"""Runs the background worker example."""

from examples.background_worker.view import App


def main() -> None:
    app = App()
    app.server.start(open_browser=False)


if __name__ == "__main__":
    main()
