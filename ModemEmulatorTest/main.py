# Test file for ESP32-S3 Modem Emulator by Petrkr.NET

from machine import Pin, SDCard
from neopixel import NeoPixel
from time import sleep

# Leds
led_red    = Pin( 3, Pin.OUT, value = 1) # Inverted
led_yellow = Pin(46, Pin.OUT, value = 0)
led_green  = Pin(45, Pin.OUT, value = 0)
neo = NeoPixel(Pin(38), 2)


# SDCard
# Slots 0, 1 are SD/MMC interface
#sd = SDCard(slot = 0, width = 1, sck = 12, cmd = 11, data = (13,), cd = 8)

# Slots 2, 3 are SPI interface
#sd = SDCard(slot = 2, width = 1, sck = 12, mosi = 11, miso = 13, cs = 14, cd = 8)


# RS-232
txd = Pin(16, Pin.OUT)
rxd = Pin(15, Pin.IN)

rts = Pin(17, Pin.OUT)
cts = Pin(18, Pin.IN)

dtr = Pin( 4, Pin.IN)
dcd = Pin( 5, Pin.OUT)

dsr = Pin( 9, Pin.OUT)
ri  = Pin( 6, Pin.OUT)

invalid = Pin(7, Pin.IN)

while True:
    print("Invalid: {} RXD: {} CTS: {} DTR: {}".format(invalid.value(), rxd.value(), cts.value(), dtr.value()))
    sleep(0.5)
