import pyautogui
import time

pyautogui.FAILSAFE = True

time.sleep(3)

pyautogui.click(200, 200)
time.sleep(1)

pyautogui.hotkey("ctrl", "l")
time.sleep(0.5)
pyautogui.write("https://www.hurb.com")
pyautogui.press("enter")

time.sleep(6)

pyautogui.click(570, 480)
time.sleep(1)

pyautogui.write("Maceió")
time.sleep(1)
pyautogui.press("enter")

time.sleep(7)

screenshot = pyautogui.screenshot()
screenshot.save("viagem_hurb.png")

print("Automação concluída! Arquivo salvo como viagem_hurb.png")
