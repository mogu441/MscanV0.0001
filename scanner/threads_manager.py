import threading
import sys
from scanner.port_scanner import ScannerApps
from state.global_state import globalState
ip = globalState.getip
class ThreadsManager:
    def __init__(self):
        self.globalState = globalState
        #全局实例化Scannerapp类
        self.scanner = ScannerApps()
        #线程表
        self.threads = []
    def start_scan(self):
         #创建端口队列线程
        result_threa = threading.Thread(target=self.scanner.get_ports,
                                        args=(self.globalState.setqueManager(), ) )                 
        result_threa.start()
    #启动扫描线程
        for i in range(200):    #启动200个线程    
            t=threading.Thread(target=self.scanner.port_scan,
                               args=(self.globalState.setqueManager(),
                                    self.globalState.setportManager(),
                                    self.globalState.getip(ip), ))
            self.threads.append(t)
            t.start()
            for th in self.threads:
                th.join()
       
TH_Manager = ThreadsManager()
        