"""
Main entry point for the RhalenPass application.

This script initializes and runs the CustomTkinter application main loop.
"""

from rhalenpass.gui import App

def main():
    """
    Instantiates the RhalenPass App and starts the GUI event loop.
    """
    app = App()
    app.mainloop()

if __name__ == "__main__":
    main()
