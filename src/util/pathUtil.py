import yaml

class PathUtil:

    def printPaths(self):
        data = self.readPaths()
        for i in range(len(data)):
            print(f'Path{i}: name: {data[i].name} path: {data[i].path}')

    def readPaths(self):
        with open("./data/data.yaml", "r") as r:
            data = yaml.safe_load(r) or []

            if not isinstance(data, list): 
                raise TypeError("Yaml root must be a list")

        return data

    def writePaths(self, data: list):  
        with open("./data/data.yaml", "w") as w:
            yaml.safe_dump(data, w)

