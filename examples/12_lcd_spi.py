"""LCD SPI 클럭 - 지금 값 확인 + 클럭을 바꿔 가며 화면 그리기 (로봇 전원 ON 필요).

SPI 클럭은 로봇이 화면에 그림을 보내는 속도다. 기본 10MHz, 1~40MHz 로 바꿀 수 있다.
같은 색 채우기를 클럭마다 여러 번 해서 한 장에 걸리는 시간을 비교한다.
끝나면 기본값(10MHz)으로 되돌린다.
"""
import time

import pinkyzero
from pinkyzero import LCD

HOST = "192.168.7.1"        # 로봇 주소. 로봇 AP(pinky_zxxxx)에 붙었으면 이대로,
                            # 공유기를 거쳐 붙으면 로봇 IP 로 바꾼다

CLOCKS_MHZ = [5, 10, 20]    # 시험할 클럭(MHz)
REPEAT = 10                 # 클럭마다 화면을 몇 번 채울지
COLORS = [(255, 0, 0), (0, 255, 0), (0, 0, 255)]   # 빨강·초록·파랑 돌아가며

pinkyzero.connect(HOST)
lcd = LCD()
lcd.backlight(True)             # 이전 실행이 꺼뒀을 수 있으니 켜고 시작

print(f"지금 SPI 클럭: {lcd.get_spi_hz() / 1e6:g} MHz")

try:
    for mhz in CLOCKS_MHZ:
        lcd.set_spi_hz(mhz * 1_000_000)
        t0 = time.time()
        for i in range(REPEAT):
            lcd.fill(*COLORS[i % len(COLORS)])
        ms = (time.time() - t0) / REPEAT * 1000
        print(f"{lcd.get_spi_hz() / 1e6:>4g} MHz : 한 장 {ms:6.1f} ms")
finally:
    lcd.set_spi_hz(10_000_000)  # 기본값으로 되돌린다
    print(f"되돌림: {lcd.get_spi_hz() / 1e6:g} MHz")
    lcd.off()                   # 화면 지우고 백라이트 끄고 종료
    pinkyzero.disconnect()      # 로봇을 코딩모드에서 내보낸다
