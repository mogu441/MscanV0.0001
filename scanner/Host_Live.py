import sys
import os
import subprocess
import platform
def ping_ip(ip, timeout=0.1):
        if platform.system().lower()=="windows":
            cmd = f"ping -n 1 -w {timeout * 1000 } {ip}"
            with open(os.devnull, 'w') as devnull:
                  result = subprocess.call(cmd, stdout=devnull,stderr=devnull)
        else:
             cmd = f"ping -c 1 -w {timeout} {ip}"
             with open(os.devnull, 'w') as devnull:
                   result = subprocess.call(cmd, stdout=devnull, stderr=devnull)
        #主机存活返回1，其他返回0
        if(result ==0):
                return 0
        else:
              return 1
        

    
        
