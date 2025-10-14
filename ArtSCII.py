from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QMainWindow, QWidget, QComboBox,
                               QMessageBox, QApplication, QVBoxLayout, QFrame, QHBoxLayout,
                               QLabel, QFileDialog, QCheckBox, QSlider, QDoubleSpinBox,
                               QPushButton, QLineEdit)
from sympy.physics.units.definitions.dimension_definitions import information
from sympy.strategies.core import switch


class MyMainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        #ASCII CHARACTER SETS.
        self.custom_ramp_text = ""
        self.asciiSets = {
            #Visual correctness. They include whitespace by default.
            'basic_set10': "@%#*+=-:. ",
            'average_set21': "@B%#&W*ohkbpxu+;:,.' ",
            'detailed_set59': """@$B%8&M#*oahkdqwZ0QLCJUYXzcvuxrjft/|(1{[?-_+~<i!Il;:,"^`'. """,

            #Stylizied visual. They do not include whitespace by default.
            'upper_letters26': "WMBRDHNKPGQAXUVFEYOZSCTJLI",
            'lower_letters22': "wmdpkaheogscvzxyrftjli",
            'only_numbers10': "8649057321 ",
            'blocks4': "█▓▒░",
            'matrix2': "01",
        }


        #Creating the main window.
        self.setWindowTitle("ArtSCII")
        self.setFixedSize(1080, 455)

        #Initializing the window structure.
        self.setupUI()

    #General setup function.
    def setupUI(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.fileArea()
        self.tuneArea()
        self.characterArea()

    # ---------- Nested Class ---------- #

    #Special Frame Subclass that is used to override drop events.
    class FileFrame(QFrame):
        def __init__(self, parent=None):
            super().__init__(parent)
            self.setAcceptDrops(True)

            self.setFrameShape(QFrame.Shape.Box)
            self.setLineWidth(2)
            self.setGeometry(10,10, 525, 80)

        def dragEnterEvent(self, event):
            if event.mimeData().hasUrls():
                event.accept()
            else:
                event.ignore()

        def dropEvent(self, event):
            if len(event.mimeData().urls()) == 1:
                file_path = (event.mimeData().urls()[0]).toLocalFile()
                if file_path.lower().endswith((".png", ".jpg", ".jpeg")):
                    print("Dropped file:", file_path)
                    event.accept()
                else:
                    QMessageBox.critical(None, 'Error!', 'Please make sure that you are dropping an image!')
                    event.ignore()
            else:
                QMessageBox.critical(None, 'Error!', 'Please make sure that you are dropping only 1 file!')
                event.ignore()

    # ---------- Nested Class END ---------- #

    # ---------- AREA INITILIAZERS ---------- #
    #Are that is the file is choosed.
    def fileArea(self):

        #Out Frame Containing File Area.
        self.fileFrame = self.FileFrame(self.central_widget)

        #ComboBox
        self.fileComboBox = QComboBox()
        self.fileComboBox.setPlaceholderText("Choose a file, or drop here.")


        #Button.
        self.fileButton = QPushButton()
        self.fileButton.setFixedWidth(70)
        self.fileButton.setText("...")
        self.fileButton.clicked.connect(self.choose_file)

        #The layout inside the first row of the outer layout.
        insideLayout = QHBoxLayout()
        insideLayout.addWidget(self.fileComboBox)
        insideLayout.addWidget(self.fileButton)

        #The big layout containing
            #1- Horizontal Layout
            #2- Text
        bigLayout = QVBoxLayout(self.fileFrame)
        bigLayout.addLayout(insideLayout)

    def tuneArea(self):

        # Frame
        tuneFrame = QFrame(self.central_widget)
        tuneFrame.setFrameShape(QFrame.Shape.Box)
        tuneFrame.setLineWidth(2)
        tuneFrame.setGeometry(10, 100, 525, 130)

        # Elements
        self.removebgCheckBox = QCheckBox()

        self.contrastSlider = QSlider(Qt.Orientation.Horizontal)
        self.contrastSlider.setMaximum(1500)
        self.contrastSlider.setMinimum(100)
        self.contrastSlider.setValue(100)
        self.contrastSlider.setMinimumWidth(170)

        self.sharpnessSlider = QSlider(Qt.Orientation.Horizontal)
        self.sharpnessSlider.setMaximum(500)
        self.sharpnessSlider.setMinimum(100)
        self.sharpnessSlider.setValue(100)
        self.sharpnessSlider.setMinimumWidth(170)


        #Labels
        removeBGLabel = QLabel("Remove Background")
        contrastLabel = QLabel("CONTRAST:")
        contrastTooltip = """
            <b>Contrast (Primary Tool)</b><br><br>
            Adjusts the difference between light and dark areas.<br><br>
            <b><u>Tip for ASCII Art:</u></b><br>
            High values simplify the image into distinct blocks of light and shadow. This creates a cleaner and more readable ASCII result.<br><br>
            <i>Recommended Range: <b>3.0</b> to <b>8.0</b> (1 is the default value and does nothing.)</i>
            """
        contrastLabel.setToolTip(contrastTooltip)
        sharpnessLabel = QLabel("SHARPNESS:")
        sharpness_tooltip = """
            <b>Sharpness (Fine-Tuning)</b><br><br>
            Enhances the edges and details in the image.<br><br>
            <b><u>Tip for ASCII Art:</u></b><br>
            Will be used *after* setting the contrast. It helps to 'outline' the shapes you've created, making the final art look more defined.<br><br>
            <i>Recommended Range: <b>-3.0</b> (blur) to <b>4.0</b> (1 is the default value and does nothing.)</i>
        """
        sharpnessLabel.setToolTip(sharpness_tooltip)
        infoLabel = QLabel("EXPERIMENT WITH THE VALUES, HOVER OVER TO LEARN WHAT THEY DO.")

        #Spinboxes
        self.contrastSpinBox = QDoubleSpinBox()
        self.contrastSpinBox.setFixedWidth(73)
        self.contrastSpinBox.setMinimum(1)
        self.contrastSpinBox.setMaximum(15)


        self.sharpnessSpinBox = QDoubleSpinBox()
        self.sharpnessSpinBox.setFixedWidth(66)
        self.sharpnessSpinBox.setMinimum(1)
        self.sharpnessSpinBox.setMaximum(5)



        # --- Top Row (Controls) ---
        topLayout = QHBoxLayout()
        topLayout.setContentsMargins(0, 0, 0, 0)
        topLayout.setSpacing(0)
        topLayout.addWidget(self.removebgCheckBox, alignment=Qt.AlignCenter, stretch=3)
        topLayout.addWidget(self.contrastSlider, alignment=Qt.AlignCenter, stretch=4)
        topLayout.addWidget(self.sharpnessSlider, alignment=Qt.AlignCenter, stretch=4)

        # --- Middle Row (Labels) ---
        midLayout = QHBoxLayout()
        midLayout.setContentsMargins(10, 0, 0, 0)

        contrastHorizontal = QHBoxLayout()
        contrastHorizontal.addWidget(contrastLabel, alignment=Qt.AlignCenter, stretch=3)
        contrastHorizontal.addWidget(self.contrastSpinBox, alignment=Qt.AlignLeft, stretch=4)

        sharpnessHorizontal = QHBoxLayout()
        sharpnessHorizontal.addWidget(sharpnessLabel, alignment=Qt.AlignCenter)
        sharpnessHorizontal.addWidget(self.sharpnessSpinBox, alignment=Qt.AlignLeft)


        midLayout.addWidget(removeBGLabel, alignment=Qt.AlignCenter, stretch=3)
        midLayout.addLayout(contrastHorizontal, stretch=4)
        midLayout.addLayout(sharpnessHorizontal, stretch=4)




        # --- Main Layout ---
        mainLayout = QVBoxLayout(tuneFrame)
        mainLayout.setContentsMargins(0, 10, 20, 0)
        mainLayout.addStretch()
        mainLayout.addLayout(topLayout)
        mainLayout.addLayout(midLayout)
        mainLayout.addStretch()
        mainLayout.addWidget(infoLabel, alignment=Qt.AlignCenter)
        mainLayout.addStretch()


        #Event Connection
        self.contrastSlider.valueChanged.connect(lambda:
                                                    self.contrastSpinBox.setValue(self.contrastSlider.value()/100))
        self.sharpnessSlider.valueChanged.connect(lambda:
                                                    self.sharpnessSpinBox.setValue(self.sharpnessSlider.value()/100))

        self.contrastSpinBox.valueChanged.connect(lambda:
                                                    self.contrastSlider.setValue(int(self.contrastSpinBox.value()*100)))
        self.sharpnessSpinBox.valueChanged.connect(lambda:
                                                    self.sharpnessSlider.setValue(int(self.sharpnessSpinBox.value()*100)))

    def characterArea(self):
        characterFrame = QFrame(self.central_widget)
        characterFrame.setFrameShape(QFrame.Shape.Box)
        characterFrame.setLineWidth(2)
        characterFrame.setGeometry(545, 10, 525, 150)


        #Checkboxes
        self.characterSort = QCheckBox()
        self.characterSort.setText("Sort By Darkness")

        self.characterReverse = QCheckBox()
        self.characterReverse.setText("Reverse Order")

        self.whiteSpaceMapping = QCheckBox()
        self.whiteSpaceMapping.setText("Whitespace Mapping")
        self.whiteSpaceMapping.stateChanged.connect(self.character_area_ui_update)

        #characterlineedit.
        self.characterLineEdit = QLineEdit()
        self.characterLineEdit.setEnabled(False)
        self.characterLineEdit.textEdited.connect(self.on_custom_ramp_changed)


        #Information Label
        self.informationLabel = QLabel()
        self.informationLabel.setText("ⓘ Choosen set includes a whitespace by default. \n"
                                      "Bright areas will be represented by it anyways.")
        self.informationLabel.setVisible(False)

        #Combobox details.
        self.characterComboBox = QComboBox()
        self.characterComboBox.setPlaceholderText('Choose Your Character Set')
        self.characterComboBox.addItem('Basic Set (10 Chars)', userData='basic_set10')
        self.characterComboBox.addItem('Average Set (21 Chars)', userData='average_set21')
        self.characterComboBox.addItem('Detailed Set (59 Chars)', userData='detailed_set59')
        self.characterComboBox.addItem('Uppercase Letters', userData='upper_letters26')
        self.characterComboBox.addItem('Lowercase Letters', userData='lower_letters22')
        self.characterComboBox.addItem('Numbers', userData='only_numbers10')
        self.characterComboBox.addItem('Blocks', userData='blocks4')
        self.characterComboBox.addItem('Matrix', userData='matrix2')
        self.characterComboBox.addItem('Custom... (Enter Below)', userData='custom')
        self.characterComboBox.setCurrentIndex(-1)
        self.characterComboBox.currentIndexChanged.connect(self.character_area_ui_update)

        #Creating Layouts
        characterLayout = QVBoxLayout(characterFrame)
        characterLayout.addWidget(self.characterComboBox)
        characterLayout.addWidget(self.characterLineEdit)

        thirdRowLayout = QHBoxLayout()
        thirdRowLayout.addWidget(self.characterSort, alignment=Qt.AlignCenter)
        thirdRowLayout.addWidget(self.characterReverse, alignment=Qt.AlignCenter)
        thirdRowLayout.addWidget(self.whiteSpaceMapping, alignment=Qt.AlignCenter)
        characterLayout.addLayout(thirdRowLayout)


        characterLayout.addWidget(self.informationLabel, alignment=Qt.AlignCenter)





    # ---------- AREA INITILIAZERS ---------- #

    # ---------- FUNCTIONS ---------- #
    def choose_file(self):
        file_Path = QFileDialog.getOpenFileName(caption='Choose File', filter="Images (*.png *.jpeg *.jpg)")
        itemCount = self.fileComboBox.count()
        if file_Path:
            if file_Path[0] == '':
                pass
            else:
                searchedIndex = self.fileComboBox.findText(file_Path[0], Qt.MatchFlag.MatchExactly)
                if searchedIndex != -1:
                    self.fileComboBox.setCurrentIndex(searchedIndex)
                else:
                    self.fileComboBox.insertItem(itemCount, file_Path[0])
                    self.fileComboBox.setCurrentIndex(itemCount)
        else:
            QMessageBox.critical(title='Choose File', text="File couldn't be loaded!")

    def character_area_ui_update(self):
        selected_key = self.characterComboBox.currentData()

        if selected_key == 'custom':
            self.characterLineEdit.setEnabled(True)
            ramp_to_use = self.custom_ramp_text
        else:
            self.characterLineEdit.setEnabled(False)
            ramp_to_use = self.asciiSets.get(selected_key)

        self.characterLineEdit.blockSignals(True)
        self.characterLineEdit.setText(ramp_to_use)
        self.characterLineEdit.blockSignals(False)

        self.update_whitespace_hint()

    def on_custom_ramp_changed(self):

        self.custom_ramp_text = self.characterLineEdit.text()

        self.update_whitespace_hint()

    def update_whitespace_hint(self):
        is_mapping_disabled = not self.whiteSpaceMapping.isChecked()
        current_ramp_text = self.characterLineEdit.text()

        if is_mapping_disabled and (' ' in current_ramp_text):
            self.informationLabel.setVisible(True)
        else:
            self.informationLabel.setVisible(False)
    # ---------- FUNCTIONS ---------- #





def main():
    app = QApplication()
    window = MyMainWindow()
    window.show()
    app.exec()


if __name__ == '__main__':
    main()