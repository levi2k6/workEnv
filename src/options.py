from optionsEnum import OptionsEnum 
from outputManager import OutputManager
from pathManager import PathManager
from util.inputUtil import InputUtil
from util.pathUtil import PathUtil  

class Options: 
    def __init__(self, inputUtil: InputUtil, pathManager: PathManager, outputManager: OutputManager):
        self.inputUtil = inputUtil
        self.pathManager = pathManager
        self.outputManager = outputManager

    def optionsInput(self) -> bool:
        print("""
            1. Add path
            2. Delete path 
            3. Update path 
            4. Swap path
            5. Show paths 
            6. Create/Update output 
            7. Exit
              """)
        userInput: int = self.inputUtil.processNumberInput("Option number: ")

        if userInput == 1:
           self.pathManager.addPath()
           return True
        elif userInput == 2:
           self.pathManager.deletePath()
           return True
        elif userInput == 3:
           self.pathManager.updatePath()
           return True
        elif userInput == 4:
           self.pathManager.swapPath()
           return True
        elif userInput == 5:
           self.pathManager.showPaths()
           return True 
        elif userInput == 6:
           self.outputManager.updateOutput()
           return True 
        elif userInput == 7: 
            return False 
        else:
            print("Unknown input")
            return True

