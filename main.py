import sys
import os
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QIcon
from ui import RunTray

def main():
    # Create the application
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(os.path.join(os.path.dirname(__file__), "Run-tray.ico")))
    
    # Ensure the app doesn't close when the last window is closed 
    # (since we only have a tray icon)
    app.setQuitOnLastWindowClosed(False)
    
    # Initialize the tray application
    runcat = RunTray()
    runcat.show()
    
    # Run the event loop
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
