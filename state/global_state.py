'''在这里存储全局变量'''
import queue
import sys
class GlovakState:
    def __init__(self):
        # 初始化所有队列
        self.q = queue.Queue()   # 用于存放端口管理器需要的项目
        self.port_queue = queue.Queue()  # 用于存放扫描成功的端口
        self.ip = None
        self.task_done = None
        self.endport = None
        self.startport = None
    # 设置IP地址
    def set_ip(self, ip):
        self.ip = ip

    def get_ip(self):
        return self.ip

    # 操作q队列的方法
    def put_que_manager_item(self, item):
        try:
            self.q.put(item)
        except queue.Full:
            sys
    def get_que_manager_item(self):
        try:
            return self.q.get(timeout=1)  # 可以设置超时，防止无限等待
        except queue.Empty:  # 或者根据需要抛出异常
            sys.exit()
    def settask(self,task_done):
        self.task_done = task_done
    def gettask(self):
        return self.task_done
    # 操作port_queue队列的方法
    def put_port(self, port):
        self.port_queue.put(port)
    #获取端口队列
    def get_port(self):
        try:
            return self.port_queue.get(timeout=1)
        except queue.Empty:
            sys.exit()
    #设置起始端口
    def setstartport(self, startport):
        self.startport = startport
    #设置截至端口
    def setendport(self, endport):
        self.endport = endport
    #获取起始端口
    def getstartport(self):
        return self.startport
    #获取截至端口
    def getendport(self):
        return self.endport

        
# 创建全局状态实例
globalState = GlovakState()