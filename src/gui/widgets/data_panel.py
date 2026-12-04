from PyQt6.QtCore import Qt
from src.gui.widgets.widgets import DataWidget, Button
from PyQt6.QtWidgets import (
    QWidget, QHBoxLayout, QVBoxLayout, QScrollArea, QSplitter
)

from src.config_loader import ConfigLoader
ConfigLoader = ConfigLoader()

class DataPanel(QWidget):
    def __init__(self, panel_settings: dict, sim_settings: dict, pendulmum_name: str, parent=None):
        super().__init__(parent)
        # Saving Settings in self
        self.settings = panel_settings
        self.sim_settings = sim_settings
        self.pendulmum_name = pendulmum_name

        self.panel_configuration()  # Main Widget Settings
        self.layout_configuration() # Creating and Configuring the Main Layout
        self.adding_buttons()       # Creating and Configuring Data-Handling Buttons
        self.adding_data_widgets()  # Creating and Configuring Data-Handling Widgets

    def panel_configuration(self):
        self.setMinimumSize(
            self.settings['width'],
            self.settings['height']
        )
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setObjectName("Panel")

    def layout_configuration(self):
        #
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(0, 0, 0, 0)
        #
        self.outer_splitter = QSplitter(Qt.Orientation.Vertical)
        self.outer_splitter.setChildrenCollapsible(False)
        self.outer_splitter.setContentsMargins(4, 4, 4, 4)
        root_layout.addWidget(self.outer_splitter)

        #
        button_widget = QWidget()
        self.button_layout = QHBoxLayout(button_widget)
        self.button_layout.setContentsMargins(0, 0, 0, 0)

        #
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)

        self.scroll_area.setFrameShape(QScrollArea.Shape.NoFrame)
        self.scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )
        self.scroll_area.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )

        #
        self.outer_splitter.addWidget(button_widget)
        self.outer_splitter.addWidget(self.scroll_area)

        #
        self.content_widget = QWidget()
        self.scroll_area.setWidget(self.content_widget)

        self.main_layout = QVBoxLayout(self.content_widget)

    def adding_buttons(self):
        self.save_button = Button('save')
        self.save_as_button = Button('save as')
        self.download_button = Button('download')

        self.save_button.clicked.connect(self.save_clicked)
        self.save_as_button.clicked.connect(self.save_as_clicked)
        self.download_button.clicked.connect(self.download_clicked)

        self.button_layout.addWidget(self.save_button)
        self.button_layout.addWidget(self.save_as_button)
        self.button_layout.addWidget(self.download_button)

    def adding_data_widgets(self):
        self.data_spin_boxes: dict = {} # Variable for storing added widgets
        # We go through the parameters and create a separate widget for each one
        for parm_name in self.sim_settings['pendulmum_parms_list']['list']:
            parm_data = self.sim_settings[parm_name]

            data_spin_box = DataWidget(
                parm_data, 
                self.sim_settings[self.pendulmum_name][parm_name]
            )
            
            self.data_spin_boxes.update({parm_name: data_spin_box})
            self.main_layout.addWidget(data_spin_box)
        
        self.main_layout.addStretch()

    def update_pendulmum(self, neu_pendulmum_name: str):
        for parm_name, widget in self.data_spin_boxes.items():
            value = widget.get_value()
            self.sim_settings[self.pendulmum_name][parm_name] = value

        self.pendulmum_name = neu_pendulmum_name
        self.data_spin_boxes.clear()

        while self.main_layout.count():
            item = self.main_layout.takeAt(self.main_layout.count() - 1)
            widget = item.widget()
        
        if widget is not None:
            widget.deleteLater()
        
        self.adding_data_widgets()

    def get_data(self) -> dict:
        return self.sim_settings

    def save_clicked(self):
        for parm_name, widget in self.data_spin_boxes.items():
            value = widget.get_value()
            self.sim_settings[self.pendulmum_name][parm_name] = value

        ConfigLoader.update_sim_settings(self.sim_settings)
        print('Data saved')

    def save_as_clicked(self):
        pass

    def download_clicked(self):
        pass