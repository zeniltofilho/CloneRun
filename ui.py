import os
import sys
import io
import winreg
from PIL import Image
from PyQt5.QtWidgets import QApplication, QSystemTrayIcon, QMenu, QAction, QMessageBox
from PyQt5.QtGui import QIcon, QPixmap
from PyQt5.QtCore import QTimer, Qt
from monitor import SystemMonitor

REGISTRY_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"
APP_NAME = "RunTray"


def _get_startup_command():
    """Retorna o comando para iniciar o app."""
    if getattr(sys, "frozen", False):
        # Executável compilado pelo PyInstaller
        return f'"{sys.executable}"'
    else:
        main_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "main.py"))
        return f'"{sys.executable}" "{main_path}"'


def is_startup_enabled():
    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, REGISTRY_KEY, 0, winreg.KEY_READ)
        winreg.QueryValueEx(key, APP_NAME)
        winreg.CloseKey(key)
        return True
    except FileNotFoundError:
        return False


def set_startup_enabled(enabled: bool):
    key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, REGISTRY_KEY, 0, winreg.KEY_SET_VALUE)
    if enabled:
        winreg.SetValueEx(key, APP_NAME, 0, winreg.REG_SZ, _get_startup_command())
    else:
        try:
            winreg.DeleteValue(key, APP_NAME)
        except FileNotFoundError:
            pass
    winreg.CloseKey(key)

class RunTray(QSystemTrayIcon):
    def __init__(self, parent=None):
        super(RunTray, self).__init__(parent)
        self.monitor = SystemMonitor()
        
        # Animation settings
        self.current_animation = "cat"
        self.frame_index = 0
        self.animations = {
            "cat": {"prefix": "cat", "frames": 6, "path": "animations/cat"},
            "horse": {"prefix": "horse", "frames": 6, "path": "animations/horse"},
            "dino": {"prefix": "dino", "frames": 8, "path": "animations/dinosaur"},
            "dragon": {"prefix": "dragon", "frames": 8, "path": "animations/dragon"},
            "burger": {"prefix": "burger", "frames": 4, "path": "animations/burger"},
            "traffic": {"prefix": "traffic", "frames": 3, "path": "animations/traffic_light"},
            "avatar": {"prefix": "avatar", "frames": 9, "path": "animations/avatar"},
            "fight": {"prefix": "fight", "frames": 12, "path": "animations/fight"},
            "kong": {"prefix": "kong", "frames": 12, "path": "animations/kong"},
            "trex": {"prefix": "trex", "frames": 12, "path": "animations/trex"},
        }
        
        self.setToolTip("RunTray - Monitorando...")
        self.frame_pixmaps = {}
        self._preload_frames()
        self.setup_menu()
        
        # Timers
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.update_stats)
        self.update_timer.start(1000) # Update stats every 1s
        
        self.anim_timer = QTimer()
        self.anim_timer.timeout.connect(self.next_frame)
        self.anim_timer.start(200) # Default animation speed
        
        self.cpu_usage = 0
        self.ram_usage = 0
        
        # Initial icon
        self.update_icon()

    def _preload_frames(self):
        """Pré-carrega todos os frames, cropando o espaço transparente e escalando para a bandeja."""
        TRAY_SIZE = 64  # pixels — aumentar para maior visibilidade na bandeja
        for anim_name, anim_info in self.animations.items():
            frames = []
            for i in range(anim_info["frames"]):
                frame_file = f"{anim_info['prefix']}_{i + 1}.png"
                icon_path = os.path.join(os.path.dirname(__file__), anim_info["path"], frame_file)
                if os.path.exists(icon_path):
                    img = Image.open(icon_path).convert("RGBA")
                    bbox = img.getbbox()
                    if bbox:
                        img = img.crop(bbox)
                    buf = io.BytesIO()
                    img.save(buf, format="PNG")
                    buf.seek(0)
                    pixmap = QPixmap()
                    pixmap.loadFromData(buf.read())
                    pixmap = pixmap.scaled(TRAY_SIZE, TRAY_SIZE, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                    frames.append(pixmap)
                else:
                    frames.append(None)
            self.frame_pixmaps[anim_name] = frames

    def setup_menu(self):
        menu = QMenu()
        
        # Animation selection submenu
        anim_menu = menu.addMenu("Trocar Animação")
        for anim_name in self.animations.keys():
            action = QAction(anim_name.capitalize(), self)
            action.triggered.connect(lambda checked, name=anim_name: self.change_animation(name))
            anim_menu.addAction(action)
            
        menu.addSeparator()

        self.startup_action = QAction("Iniciar com o Windows", self)
        self.startup_action.setCheckable(True)
        self.startup_action.setChecked(is_startup_enabled())
        self.startup_action.triggered.connect(self.toggle_startup)
        menu.addAction(self.startup_action)

        menu.addSeparator()
        
        about_action = QAction("Sobre", self)
        about_action.triggered.connect(self.show_about)
        menu.addAction(about_action)
        
        exit_action = QAction("Sair", self)
        exit_action.triggered.connect(sys.exit)
        menu.addAction(exit_action)
        
        self.setContextMenu(menu)

    def toggle_startup(self):
        enabled = self.startup_action.isChecked()
        set_startup_enabled(enabled)

    def change_animation(self, name):
        self.current_animation = name
        self.frame_index = 0
        self.update_icon()

    def update_stats(self):
        stats = self.monitor.get_stats()
        self.cpu_usage = stats["cpu"]
        self.ram_usage = stats["ram"]
        
        self.setToolTip(f"CPU: {self.cpu_usage}% | RAM: {self.ram_usage}%")
        
        # Adjust animation speed based on CPU
        # Higher CPU = Lower interval = Faster animation
        new_interval = max(20, int(200 - (self.cpu_usage * 1.8)))
        self.anim_timer.setInterval(new_interval)

    def next_frame(self):
        anim_info = self.animations[self.current_animation]
        
        # Logic for state-based animations (like dragon or dino)
        if self.current_animation == "dragon":
            if self.cpu_usage < 20:
                self.frame_index = 0 # Sleep
            elif self.cpu_usage < 60:
                self.frame_index = 1 # Idle
            else:
                # Fire animation (frames 3-7)
                self.frame_index = (self.frame_index % 4) + 3
        elif self.current_animation == "traffic":
            if self.cpu_usage < 30: self.frame_index = 0 # Green
            elif self.cpu_usage < 70: self.frame_index = 1 # Yellow
            else: self.frame_index = 2 # Red
        elif self.current_animation == "burger":
            if self.cpu_usage < 25: self.frame_index = 0
            elif self.cpu_usage < 50: self.frame_index = 1
            elif self.cpu_usage < 75: self.frame_index = 2
            else: self.frame_index = 3
        elif self.current_animation == "kong":
            if self.cpu_usage < 20:
                # Idle (frames 1-2)
                self.frame_index = self.frame_index % 2
            elif self.cpu_usage < 60:
                # Walk (frames 5-8)
                self.frame_index = (self.frame_index % 4) + 4
            else:
                # Run (frames 9-12)
                self.frame_index = (self.frame_index % 4) + 8
        elif self.current_animation == "trex":
            if self.cpu_usage < 20:
                # Idle (frames 1-2)
                self.frame_index = self.frame_index % 2
            elif self.cpu_usage < 60:
                # Walk (frames 5-8)
                self.frame_index = (self.frame_index % 4) + 4
            else:
                # Run (frames 9-12)
                self.frame_index = (self.frame_index % 4) + 8
        else:
            # Standard looping animation
            self.frame_index = (self.frame_index + 1) % anim_info["frames"]
            
        self.update_icon()

    def update_icon(self):
        pixmaps = self.frame_pixmaps.get(self.current_animation, [])
        idx = self.frame_index
        if idx < len(pixmaps) and pixmaps[idx] is not None:
            self.setIcon(QIcon(pixmaps[idx]))
        else:
            # Fallback: carregar direto sem crop
            anim_info = self.animations[self.current_animation]
            frame_file = f"{anim_info['prefix']}_{idx + 1}.png"
            icon_path = os.path.join(os.path.dirname(__file__), anim_info["path"], frame_file)
            if os.path.exists(icon_path):
                self.setIcon(QIcon(icon_path))

    def show_about(self):
        QMessageBox.information(None, "RunTray", "Monitor de sistema com animações interativas.\nDesenvolvido por Manus.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    
    runcat = RunTray()
    runcat.show()
    
    sys.exit(app.exec_())
