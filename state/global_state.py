'''在这里存储全局变量'''
import queue
class GlovakState:
    def __init__(self):
        self.q = queue.Queue()
        self.portQueue = queue.Queue()
        self.ip = None
    def getip(self, ip):
             self.ip = ip
             return self.ip
    #端口队列
    def setqueManager(self):
         return self.q
    #扫描成功的端口将放入此队列
    def setportManager(self):
         return self.portQueue
globalState = GlovakState()
             
    