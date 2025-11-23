import os
def draw_logo():
    #r string is used to generate raw string 
    print(r'''
  __ _ _   _  ___  ___ ___ 
 / _` | | | |/ _ \/ __/ __|
| (_| | |_| |  __/\__ \__ \
 \__, |\__,_|\___||___/___/
  __/ |                    
 |___/     
          
          ''')
    
def clear_screen():
    os.system("cls")
    draw_logo()