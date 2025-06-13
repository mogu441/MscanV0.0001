import queue
import socket

class ScannerApps:
    def __init__(self):
        self.running = False
    #扫描工作
    def port_scan(self,q,port_que,ip):
        while self.running:
            try:
                queue_port = q.get(timeout=2)
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.settimeout(0.1)
                    result = s.connect((ip,queue_port))
                    if result == 0: 
                        port_que.put(queue_port) #扫描到的端口添加到队列
            #捕捉空队列情况
            except socket.error:
                print("ERROR")
                break
            except queue.Empty:
                break
            except Exception as e:
                print(e)
    #创建端口工作
    def get_ports(self,port_queue):
        self.running = True
    #创建1024个端口放入队列
        try:
            for scan_ports in range(1,1024):
                #放入队列
                port_queue.put(scan_ports)
        except queue.Full:
                print("Full")
                return port_queue
        finally:
            self.running = False
