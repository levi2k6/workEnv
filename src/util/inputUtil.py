class InputUtil:
    def processStringInput(self, message: str) -> str:
        inputData = input(message);
        if inputData.isdigit():
            print("input is not a text")
            return ""

        return inputData

    def processNumberInput(self, message: str) -> int: 
        userInput = input(message);
        if userInput.isdigit() and 0 <= int(userInput) <= 100:
            userInput = int(userInput)
            return userInput
        else:
            raise RuntimeError("input is not a number") 
