import pyautogui
import time
import os
from datetime import datetime


def draw_circle():
    print("ペイントを開いてください。3秒後に円を描きます...")
    time.sleep(3)
    distance = 200
    while distance > 0:
        pyautogui.dragRel(distance, 0, duration=0.1)
        distance -= 5
        pyautogui.dragRel(0, distance, duration=0.1)
        pyautogui.dragRel(-distance, 0, duration=0.1)
        distance -= 5
        pyautogui.dragRel(0, -distance, duration=0.1)


def type_memo():
    print("メモ帳をクリックしてアクティブにしてください。3秒後にタイピングします...")
    time.sleep(3)
    pyautogui.write("Hello! I am your Python robot.", interval=0.1)


def take_screenshot():
    try:
        delay = int(input("何秒後にスクリーンショットを撮りますか？（例: 3）: "))
    except ValueError:
        print("正しい数字を入力してください。")
        return

    print(f"{delay}秒後にスクリーンショットを保存します...")
    time.sleep(delay)

    os.makedirs("screenshots", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"screenshots/screenshot_{timestamp}.png"

    screenshot = pyautogui.screenshot()
    screenshot.save(filename)
    print(f"スクリーンショットを保存しました: {filename}")


def show_mouse_position():
    print("マウス座標をリアルタイム表示します。終了するには Ctrl+C を押してください。")
    print("-" * 40)
    try:
        while True:
            x, y = pyautogui.position()
            print(f"\rマウス座標: X={x:4d}, Y={y:4d}", end="", flush=True)
            time.sleep(0.1)
    except KeyboardInterrupt:
        print("\n座標表示を終了しました。")


# --- メイン処理 ---
print("=== Python自動化メニュー ===")
print("1: ペイントで円（渦巻き）を描く")
print("2: メモ帳に文字を打つ")
print("3: スクリーンショットを保存する")
print("4: マウス座標をリアルタイム表示する")
print("q: 終了する")

choice = input("実行したい番号を入力してEnterを押してください: ")

if choice == "1":
    draw_circle()
elif choice == "2":
    type_memo()
elif choice == "3":
    take_screenshot()
elif choice == "4":
    show_mouse_position()
elif choice == "q":
    print("プログラムを終了します。")
else:
    print("正しい番号を選んでください。")
