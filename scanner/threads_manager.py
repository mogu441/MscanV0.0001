import threading
import sys
import time
from scanner.port_scanner import ScannerApps
from state.global_state import globalState
class ThreadsManager:
    def __init__(self):
        self.globalState = globalState
        #全局实例化Scannerapp类
        self.scanner = ScannerApps()
        #线程表
        self.threads = []
    def start_scan(self):
         #创建端口队列线程
        result_threa = threading.Thread(target=self.scanner.get_ports)                 
        result_threa.start()
        result_threa.join()
        
    #启动扫描线程
        for i in range(200):    #启动200个线程    
            t=threading.Thread(target=self.scanner.port_scan,
                               args=(self.globalState.get_ip(), ))
            self.threads.append(t)
            t.start()
        for th in self.threads:
                th.join()               
TH_Manager = ThreadsManager()
        