#主程序
import socket
import time
import queue
import sys
from state.global_state import globalState
from scanner.cli import display_banner
from scanner.cli import main_menu
from scanner.Host_Live import ping_ip
from scanner.threads_manager import TH_Manager
from state.global_state import globalState

#打印最终结果
def print_progress(ip):
      hostname = socket.getfqdn(ip)
      print("[*]the result is :")
      time.sleep(4)
      print("[*]IP:[%s]" % ip)
      print("[*]HOSTNAME:[%s]" % hostname)
      while True:
        try:
            print("[*]*PORT[%s]open!"%(globalState.get_port()))
                
        except queue.Empty:
            print("[*]DONE!!!(%s)" % (time.ctime()))
            break

      
        

#程序运行入口
def main():
        #进入菜鸟模式
        if len(sys.argv) < 2:
            main_menu(display_banner)
            if globalState.gettask() ==0:
                TH_Manager.start_scan()
                print_progress(globalState.get_ip())
        else:
            #进入命令行模式
            display_banner()
            print("[*]start time:%s" %(time.ctime()))
            ip = sys.argv[1]
            try:
                globalState.set_ip(ip)
            except ValueError as e:
                print("Invaild ip address!:e")
                sys.exit()
            print("[*]target:%s" %(ip))
            if ping_ip(ip) == 0:
                print("[*]目标主机存活(即将开始扫描)")
                #time.sleep(5)
                globalState.setstartport(1)
                globalState.setendport(1024)
                TH_Manager.start_scan()
                print_progress(ip)
            else:
                print("[*]目标主机不存在(请重新输入)")
                sys.exit()
if __name__ == '__main__':
    main()            


#print("SCAN START MISSION...(%s)" %(time.ctime()) )
