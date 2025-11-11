import socket
import cv2
import numpy as np

# ポート
PORT = 5000

# サーバーソケットの作成とバインド
client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client.bind(("", PORT))
print(f"client listening on port {PORT}...")

while True:
    # データの受信
    data, addr = client.recvfrom(65536)
    nparr = np.frombuffer(data, np.uint8)
    frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    # フレームが正しくデコードされたか確認
    if frame is None:
        continue

    # フレームの表示
    cv2.imshow("Received Frame", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# サーバーソケットのクローズ
client.close()
# cv2ウィンドウの破棄
cv2.destroyAllWindows()