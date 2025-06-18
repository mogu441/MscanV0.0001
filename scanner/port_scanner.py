import queue
import socket
import sys
from state.global_state import globalState
class ScannerApps:
    def __init__(self):
        self.running = True
    #扫描工作
    def port_scan(self,ip):
        while self.running :
            port = globalState.get_que_manager_item()
            if port is None:
                break
            try:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.settimeout(0.1)
                    result = s.connect_ex((ip,port))
                    if result == 0: 
                        globalState.put_port(port) #扫描到的端口添加到队列
            #捕捉错误
            except socket.timeout:
                continue
            except socket.error as e:
                pass
            except queue.Empty:
                break

    #创建端口工作
    def get_ports(self):
        startport = globalState.getstartport()
        endport = globalState.getendport()
    #创建端口放入队列
        try:
            for scan_ports in range(int(startport), int(endport)):
                #放入队列
                globalState.put_que_manager_item(scan_ports)
        except queue.Full:
                pass
       

                
