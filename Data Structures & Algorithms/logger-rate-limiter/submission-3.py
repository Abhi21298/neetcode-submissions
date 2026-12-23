class Logger:

    def __init__(self):
        self.messages = dict()


    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
        t = self.messages.get(message, None)
        if t is None or (timestamp >= t + 10):
            self.messages[message] = timestamp
            return True
        
        return False

# Your Logger object will be instantiated and called as such:
# obj = Logger()
# param_1 = obj.shouldPrintMessage(timestamp,message)