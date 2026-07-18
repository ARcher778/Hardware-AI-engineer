"""Application startup entry point."""

from hae.core.logger import Logger


def main() -> None:
    """Configure runtime services and start the application."""
    Logger.configure()
    print("Hardware AI Engineer is ready.")


if __name__ == "__main__":
    main()
