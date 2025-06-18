import sys
import time
from state.global_state import globalState
from scanner.Host_Live import ping_ip
def display_banner():
    print("    ███╗   ███╗███████╗ ██████╗ █████╗ ███╗   ██╗███████╗██████╗       ██╗   ██╗ ██████╗    ██╗ ")
    print("    ████╗ ████║██╔════╝██╔════╝██╔══██╗████╗  ██║██╔════╝██╔══██╗      ██║   ██║██╔═████╗  ███║ ")
    print("    ██╔████╔██║███████╗██║     ███████║██╔██╗ ██║█████╗  ██████╔╝█████╗██║   ██║██║██╔██║  ╚██║ ")
    print("    ██║╚██╔╝██║╚════██║██║     ██╔══██║██║╚██╗██║██╔══╝  ██╔══██╗╚════╝╚██╗ ██╔╝████╔╝██║   ██║ ")
    print("    ██║ ╚═╝ ██║███████║╚██████╗██║  ██║██║ ╚████║███████╗██║  ██║       ╚████╔╝ ╚██████╔╝██╗██║ ")
    print("    ╚═╝     ╚═╝╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝        ╚═══╝   ╚═════╝ ╚═╝╚═╝ ")
    print("█████╗█████╗█████╗█████╗█████╗█████╗█████╗█████╗█████╗█████╗█████╗█████╗█████╗█████╗█████╗█████╗")
    print("╚════╝╚════╝╚════╝╚════╝╚════╝╚════╝╚════╝╚════╝╚════╝╚════╝╚════╝╚════╝╚════╝╚════╝╚════╝╚════╝")

def main_menu(func):
    #打印欢迎logo界面
    func()
    print("============================================================================================")
    print("[*]你选择了菜鸟模式（扫描将以选项模式开始(输入q 或 Q 退出)）")
    while True:
        try:
            ip = input("[*]请输入ip地址:")
            if (ip == 'q' or ip == 'Q'):
                    break
        except KeyboardInterrupt:
            print("\n")
            print("[*]You choose exit()!")   
            break 
        try:
            print("[*]target ip (%s)is setting" %(ip) )
            globalState.set_ip(ip)
            if(ping_ip(globalState.get_ip()==0)):
                print("please choose the scanner mode!")
                print("[*]1.全扫描.(1-65535)")
                print("[*]2.自定义端口范围扫描")
                argvs = input("please enter:")
                try:
                    if (argvs == '1'):
                        print("[*]你选择了常规扫描")
                        print("将在2s后开始")
                        globalState.setstartport(1)
                        globalState.setendport(65535)
                        time.sleep(2)
                        globalState.settask(0)
                        break

                    if (argvs == '2'):
                        print("[*]你选择了自定义扫描")
                        startport = input("[*]请输入起点端口:")
                        globalState.setstartport(startport)
                        endport = input("[*]请输入截止端口:")
                        globalState.setendport(endport)
                        globalState.settask(0)
                        break
                except KeyboardInterrupt:
                    print("\n")
                    print("[*]You choose exit()!")
        except ValueError as e:
            print("[*]ERROR: %s" %(e))
            print("目标主机不存在")
        except KeyboardInterrupt:
            print("\n")
            print("[*]You choose exit()!")
            sys.exit()