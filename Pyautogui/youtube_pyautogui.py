import pyautogui as pa
import time
import pyperclip 
pa.PAUSE = 1

# time.sleep(5)
# print(pa.position()) # rastrear posição do ponteiro do mouse

pa.press('win')
pa.write("opera")
pa.press('ENTER')
pa.write("youtube.com")
pa.press('ENTER')
time.sleep(4)
pa.press(';')
pa.write("Die for you")
# pyperclip.copy("legião urbana") # copia o texto(usado por conta do acento)
# pa.hotkey('ctrl','v')
pa.press('ENTER')
time.sleep(1)
pa.click(979, 386)
