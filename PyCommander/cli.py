try:
    import socket, argparse
    from colorama import Fore, init
except ModuleNotFoundError:
    print('Colorama not found! Please install colorama!')
init(autoreset=True)

logo = r"""
    __   ___   ___ ___  ___ ___   ____  ____   ___      ___  ____  
   /  ] /   \ |   |   ||   |   | /    ||    \ |   \    /  _]|    \ 
  /  / |     || _   _ || _   _ ||  o  ||  _  ||    \  /  [_ |  D  )
 /  /  |  O  ||  \_/  ||  \_/  ||     ||  |  ||  D  ||    _]|    / 
/   \_ |     ||   |   ||   |   ||  _  ||  |  ||     ||   [_ |    \ 
\     ||     ||   |   ||   |   ||  |  ||  |  ||     ||     ||  .  \
 \____| \___/ |___|___||___|___||__|__||__|__||_____||_____||__|\_|
                                                                   
"""

warn = """
************************************************************
*                          WARNING                         *
************************************************************
*                                                          *
*  This tool is intended for authorized security testing   *
*  and approved penetration testing only.                  *
*                                                          *
*  Use on systems without explicit permission from the     *
*  owner is illegal and may result in criminal or civil    *
*  penalties.                                              *
*                                                          *
*  By continuing, you confirm that you are authorized      *
*  to perform these actions.                               *
*                                                          *
************************************************************
"""


def show_cli():
    print(logo)
    print(Fore.RED + warn)