from options import Options
from outputManager import OutputManager 
from pathManager import PathManager
from util.inputUtil import InputUtil
from util.pathUtil import PathUtil

inputUtil: InputUtil = InputUtil()
pathUtil: PathUtil = PathUtil()


outputManager: OutputManager = OutputManager()
pathManager: PathManager = PathManager(pathUtil, inputUtil)
options: Options = Options(inputUtil, pathManager, outputManager) 

isRunning: bool = True

while isRunning:
    isRunning = options.optionsInput()




