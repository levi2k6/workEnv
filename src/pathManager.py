from util.inputUtil import InputUtil
from util.pathUtil import PathUtil
from pathlib import Path

class PathManager:
    def __init__(self, pathUtil: PathUtil, inputUtil: InputUtil):
            self.pathUtil = pathUtil
            self.inputUtil = inputUtil

    def addPath(self):
        newName = self.inputUtil.processStringInput("Path name: ")
        if newName == "":
            return
        newPath = self.inputUtil.processStringInput("Project path: ")
        if newPath == "":
            return
    
        checkPath = Path(newPath).expanduser()
        if(not checkPath.exists()):
            print("Path directory can't be found");
            return

        data = self.pathUtil.readPaths();
        data.append({"name": newName, "path": newPath})
        self.pathUtil.writePaths(data)

        print("Successfully added new path")

    def deletePath(self):
        data = self.pathUtil.readPaths();
        for i in range(len(data)): 
            print(f'Path [number: {i}, name: {data[i]["name"]}, path: {data[i]["path"]}]')

        pathNumber = self.inputUtil.processNumberInput("Path number: ")
        if not pathNumber < len(data):
            print("Invalid number input")
            return

        data.pop(pathNumber)
        self.pathUtil.writePaths(data)

        print("Successfully deleted path")

    def updatePath(self):
        data = self.pathUtil.readPaths();
        for i in range(len(data)): 
            print(f'Path [number: {i}, name: {data[i]["name"]}, path: {data[i]["path"]}]')

        numberInput = self.inputUtil.processNumberInput("Number: ")
        if not numberInput < len(data):
            print("Invalid number input")
            return

        newPath = self.inputUtil.processStringInput("New project path: ")
        if(newPath == ""):
            return

        checkPath = Path(newPath).expanduser()
        if(not checkPath.exists()):
            print("Path directory can't be found");
            return

        data[numberInput]["path"] = newPath 

        self.pathUtil.writePaths(data)

        print("Successfully updated path")

    def swapPath(self):
        data = self.pathUtil.readPaths();
        for i in range(len(data)): 
            print(f'Path [number: {i}, name: {data[i]["name"]}, path: {data[i]["path"]}]')

        swap1: int = self.inputUtil.processNumberInput("First path number to be swapped: ");
        swap2: int = self.inputUtil.processNumberInput("Second path number to be swapped: ");
        if not swap1 < len(data) and not swap2 < len(data):
            print("Invalid number input")
            return

        swap1Save = data[swap1]

        data[swap1] = data[swap2]
        data[swap2] = swap1Save 

        self.pathUtil.writePaths(data);

        print("Successfully swaped paths")
        

    def showPaths(self):
        data = self.pathUtil.readPaths()
        for i in range(len(data)):
            print(f'Path{i} [ name: {data[i]["name"]} | path: {data[i]["path"]}')


