import cv2
import numpy as np
import time
import sys
from robodk.robolink import Robolink, ITEM_TYPE_TARGET

RDK = Robolink()

robot = RDK.Item("ABB IRB 1200-5/0.9")
narzedzie = RDK.Item("RobotiQ 2F-85 Gripper (Open)")
klocek = RDK.Item("Cube 60mm")
stacja = RDK.ActiveStation()

home = RDK.Item("Home", ITEM_TYPE_TARGET)
pick = RDK.Item("Pick", ITEM_TYPE_TARGET)
drop_red = RDK.Item("DropRed", ITEM_TYPE_TARGET)
drop_green = RDK.Item("DropGreen", ITEM_TYPE_TARGET)
drop_blue = RDK.Item("DropBlue", ITEM_TYPE_TARGET)

elementy_do_sprawdzenia = {
    "Robot ('ABB IRB 1200-5/0.9 Base')": robot,
    "Chwytak ('RobotiQ 2F-85 Gripper (Open)')": narzedzie,
    "Klocek ('Cube 60mm')": klocek,
    "Punkt 'Home'": home,
    "Punkt 'Pick'": pick,
    "Punkt 'DropRed'": drop_red,
    "Punkt 'DropGreen'": drop_green,
    "Punkt 'DropBlue'": drop_blue
}

for nazwa_wyswietlana, element in elementy_do_sprawdzenia.items():
    if not element.Valid():
        print(f"BLAD: Nie moge znalezc elementu: {nazwa_wyswietlana}")
        sys.exit()
        
#program
        
pozycja_startowa_klocka = klocek.Pose()

kamerka = cv2.VideoCapture(0)

def wykryj_kolor(obraz):
    h, w = obraz.shape[:2]
    srodek = obraz[h//4 : 3*h//4, w//4 : 3*w//4]
    hsv = cv2.cvtColor(srodek, cv2.COLOR_BGR2HSV)
    
    kolory = {
        "czerwony": [(np.array([0, 120, 70]), np.array([10, 255, 255])),
                     (np.array([170, 120, 70]), np.array([180, 255, 255]))],
        "zielony":  [(np.array([36, 80, 80]), np.array([86, 255, 255]))],
        "niebieski": [(np.array([100, 80, 80]), np.array([130, 255, 255]))]
    }
    
    for nazwa, zakresy in kolory.items():
        maska = np.zeros(hsv.shape[:2], dtype=np.uint8)
        for (dolny, gorny) in zakresy:
            maska = maska | cv2.inRange(hsv, dolny, gorny)
            
        if cv2.countNonZero(maska) > 2000: 
            return nazwa
            
    return None

print("Program uruchomiony! Pokaz kolor do kamery.")

while True:
    ok, klatka = kamerka.read()
    if not ok:
        continue
    klatka = cv2.flip(klatka, 1)
    cv2.imshow("Q aby wyjsc", klatka)
    
    if cv2.waitKey(10) & 0xFF == ord('q'):
        break

    znaleziony_kolor = wykryj_kolor(klatka)

    if znaleziony_kolor:
        print(f"Wykryto kolor: {znaleziony_kolor.upper()}! Zaczynam ruch...")
        
        klocek.setParentStatic(stacja)
        klocek.setPose(pozycja_startowa_klocka)

        robot.MoveJ(home)
        robot.MoveJ(pick)
        
        klocek.setParentStatic(narzedzie)
        
        if znaleziony_kolor == "czerwony":
            robot.MoveJ(drop_red)
        elif znaleziony_kolor == "zielony":
            robot.MoveJ(drop_green)
        elif znaleziony_kolor == "niebieski":
            robot.MoveJ(drop_blue)
            
        klocek.setParentStatic(stacja)
        
        robot.MoveJ(home)
        
        print("Zrobione! Masz 3 sekundy na podstawienie nowego klocka...")
        time.sleep(3)
        print("Czekam na nowy kolor...")

kamerka.release()
cv2.destroyAllWindows()
