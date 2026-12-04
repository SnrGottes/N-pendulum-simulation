from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QMainWindow, QHBoxLayout, QVBoxLayout, QSplitter,
    QWidget, QScrollArea
)

from src.gui.widgets.widgets import CreatePendulmum

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.window_configuration() # Main window settings
        self.panels_connect()       # Connecting and creating custom panels
        self.layout_configuration() # Window layout and filling

    def window_configuration(self):
        # Saving settings in self
        from src.config_loader import ConfigLoader
        self.gui_settings = ConfigLoader.get_gui_settings()
        self.sim_settings = ConfigLoader.get_sim_settings()

        self.setMinimumSize(
            self.gui_settings['main_window']['width'],
            self.gui_settings['main_window']['height']
        )
        self.setWindowTitle(self.gui_settings['main_window']['title'])

    def panels_connect(self):
        # Import custom panel widgets
        from src.gui.widgets.buttons_panel import ButtonsPanel
        from src.gui.widgets.graph_panel import GraphPanel
        from src.gui.widgets.pendulmum_select_panel import PendulmumSelectPanel
        from src.gui.widgets.data_panel import DataPanel

        # Creating Custom Panels
        self.ButtonsPanel = ButtonsPanel(
            self.gui_settings['panels']['buttons_panel']
        )
        
        self.GraphPanel = GraphPanel(
            self.gui_settings['panels']['graph_panel']
        )
        self.PendulmumSelectPanel = PendulmumSelectPanel(
            self.gui_settings['panels']['pendulmum_select_panel'],
            self.sim_settings,
            self.sim_settings['pendulmums_list']['list'][0]
        )
        self.DataPanel = DataPanel(
            self.gui_settings['panels']['data_panel'],
            self.sim_settings,
            self.sim_settings['pendulmums_list']['list'][0]
        )

        self.PendulmumSelectPanel.select_signal.connect(self.DataPanel.update_pendulmum)
        self.PendulmumSelectPanel.create_signal.connect(self.handle_data_request)

    def layout_configuration(self):
        # Creating and Configuring the Main Window Layout
        splitter = QSplitter(Qt.Orientation.Vertical)
        splitter.setChildrenCollapsible(False)

        # Adding Panels to the Main Layout
        splitter.addWidget(self.ButtonsPanel)
        splitter.addWidget(self.GraphPanel)

        # Creating and Configuring an Additional Layout
        sub_splitter = QSplitter(Qt.Orientation.Horizontal)
        sub_splitter.setChildrenCollapsible(False)

        # Adding the remaining widgets and finalizing the main layout 
        sub_splitter.addWidget(self.PendulmumSelectPanel)
        sub_splitter.addWidget(self.DataPanel)

        splitter.addWidget(sub_splitter)

        self.setCentralWidget(splitter)

    def handle_data_request(self):
        data = self.DataPanel.get_data()
        
        self.neu_pendulmum_widget = CreatePendulmum(
            data, 
            self.gui_settings['create_pendulmum_widget']
        )
        self.neu_pendulmum_widget.show()
        self.neu_pendulmum_widget.raise_()
        self.neu_pendulmum_widget.activateWindow()
        self.neu_pendulmum_widget.signal.connect(self.create_pendulmum)

    def create_pendulmum(self, name: str):
        print(name)