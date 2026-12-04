from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QWidget, QLabel, QDoubleSpinBox, QPushButton, 
    QSizePolicy, QLineEdit,
    QHBoxLayout, QVBoxLayout
)

#
class Button(QPushButton):
    def __init__(self, text: str = '', parent = None):
        super().__init__(parent)
        self.setText(text)
        self.setObjectName('Button')
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

# Custom Sub-Widget for Retrieving Data
class DataSpinBox(QDoubleSpinBox):
    def __init__(self, values_data: dict, value: float, parent=None):
        super().__init__(parent)
        self.setRange(values_data['min_value'], values_data['max_value'])
        self.setValue(value)
        self.setSingleStep(values_data['step'])
        self.setObjectName('data_spin_box')

# Custom Label Sub-Widget
class Label(QLabel):
    def __init__(self, text: str = '', parent=None):
        super().__init__(parent)
        self.setText(text)
        self.setObjectName('label')

#
class PendulmumWidget(QWidget):
    pendulmum_selected_signal = pyqtSignal(str)
    def __init__(self, height: int, color: str = '#fff', title: str = '', parent = None):
        super().__init__(parent)
        self.pendulmum_name = title

        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setFixedHeight(height)

        layout = QHBoxLayout()
        layout.setSpacing(0)
        layout.setContentsMargins(0, 0, 0, 0)

        self.button = Button(self.pendulmum_name)
        self.button.setObjectName('Pendulmum_button')
        self.button.clicked.connect(self.pendulmum_selected)
        self.button.setStyleSheet(self.button.styleSheet() + f'''
            color: {color}; 
            border: 2px solid {color}
        ''')
        layout.addWidget(self.button)
        self.setLayout(layout)

    def pendulmum_selected(self):
        self.pendulmum_selected_signal.emit(self.pendulmum_name)

#
class NeuPendulmumWidget(QWidget):
    def __init__(self, height: int, parent = None):
        super().__init__(parent)

        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setFixedHeight(height)

        layout = QHBoxLayout()
        layout.setSpacing(0)
        layout.setContentsMargins(0, 0, 0, 0)

        self.button = Button('+')
        self.button.setObjectName('Pendulmum_button')
        self.button.setStyleSheet(self.button.styleSheet() + f'''
            color: #aaa; 
            border: 2px solid #aaa;
            font-weight: bold;
            font-size: 14px;
        ''')
        layout.addWidget(self.button)
        self.setLayout(layout)
        
# A custom widget for retrieving and displaying data
class DataWidget(QWidget):
    def __init__(self, data: dict, value: float, parent=None):
        super().__init__(parent)

        layout = QHBoxLayout()
        layout.setSpacing(0)
        layout.setContentsMargins(0, 0, 0, 0)
        
        self.title = Label(data['title'])
        self.title.setToolTip(data['tool_tip'])

        self.data_spin_box = DataSpinBox(data['values'], value)

        self.unit_label = Label(data['unit'])

        layout.addWidget(self.title)
        layout.addWidget(self.data_spin_box)
        layout.addWidget(self.unit_label)

        
        self.setLayout(layout)

    def get_value(self):
        return self.data_spin_box.value()

#
class CreatePendulmum(QWidget):
    signal = pyqtSignal(str)
    def __init__(self, data: dict, settings: dict, parent = None):
        super().__init__(parent)
        self.data = data
        self.settings = settings

        self.widget_configuration()
        self.name_identification()
        self.fill_layout()

    def widget_configuration(self):
        self.setWindowTitle(self.settings['title'])
        self.setMinimumSize(
            self.settings['width'],
            self.settings['height']
        )

        self.setWindowFlags(self.windowFlags() | Qt.WindowType.WindowStaysOnTopHint)

    def name_identification(self):
        self.name = 'pendulmum_'
        pendulmum_number = 1
        while True:
            temporary_name = self.name + str(pendulmum_number)

            if temporary_name in self.data['pendulmums_list']['list']:
                pendulmum_number += 1
            else:
                break

        self.name += str(pendulmum_number)

    def fill_layout(self):
        self.layout = QVBoxLayout()
        self.main_layout = QHBoxLayout()
        self.layout.addLayout(self.main_layout)
        self.layout.addStretch()

        self.error_label = Label()
        self.error_label.setStyleSheet(self.error_label.styleSheet() + 'color: red')
        self.layout.addWidget(self.error_label)

        self.line_edit = QLineEdit()
        self.line_edit.setText(self.name)
        self.main_layout.addWidget(self.line_edit)

        self.btn = Button('create')
        self.btn.clicked.connect(self.btn_clicked)
        self.main_layout.addWidget(self.btn)

        self.setLayout(self.layout)

    def btn_clicked(self):
        self.name = self.line_edit.text()
        if self.name in self.data['pendulmums_list']['list']:
            if self.error_label.text().replace("!", "") != "The pendulum's name must not match any existing names":
                self.error_label.setText("The pendulum's name must not match any existing names")
            else:
                self.error_label.setText(self.error_label.text() + '!')

        elif " " in self.name:
            if self.error_label.text().replace("!", "") != "The pendulum's name must not contain any spaces":
                self.error_label.setText("The pendulum's name must not contain any spaces")
            else:
                self.error_label.setText(self.error_label.text() + '!')
        else:
            print(self.name)
            self.signal.emit(self.name)