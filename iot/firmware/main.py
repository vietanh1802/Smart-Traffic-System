from yolobit import *
button_a.on_pressed = None
button_b.on_pressed = None
button_a.on_pressed_ab = button_b.on_pressed_ab = -1
from mqtt import *
from aiot_lcd1602 import LCD1602
from event_manager import *
import time
from aiot_rgbled import RGBLed
from machine import Pin, SoftI2C
from aiot_dht20 import DHT20

aiot_lcd1602 = LCD1602()

def on_mqtt_message_receive_callback__dadn_led_1_(state1):
  global led1, led2, led3, led4, state2, state3, state4
  led1 = state1

def on_mqtt_message_receive_callback__dadn_led_2_(state2):
  global led1, led2, led3, led4, state1, state3, state4
  led2 = state2

def on_mqtt_message_receive_callback__dadn_led_3_(state3):
  global led1, led2, led3, led4, state1, state2, state4
  led3 = state3

def on_mqtt_message_receive_callback__dadn_led_4_(state4):
  global led1, led2, led3, led4, state1, state2, state3
  led4 = state4

event_manager.reset()

tiny_rgb = RGBLed(pin1.pin, 4)

# Mô tả hàm này...
def traffic():
  global led1, led2, led3, led4, state1, state2, state3, state4, aiot_lcd1602, aiot_dht20, tiny_rgb
  if led1 == '0':
    tiny_rgb.show(1, hex_to_rgb('#ff0000'))
  elif led1 == '1':
    tiny_rgb.show(1, hex_to_rgb('#00ff00'))
  if led2 == '0':
    tiny_rgb.show(2, hex_to_rgb('#ff0000'))
  elif led2 == '1':
    tiny_rgb.show(2, hex_to_rgb('#00ff00'))
  if led3 == '0':
    tiny_rgb.show(3, hex_to_rgb('#ff0000'))
  elif led3 == '1':
    tiny_rgb.show(3, hex_to_rgb('#00ff00'))
  if led4 == '0':
    tiny_rgb.show(4, hex_to_rgb('#ff0000'))
  elif led4 == '1':
    tiny_rgb.show(4, hex_to_rgb('#00ff00'))

# Mô tả hàm này...
def lcd():
  global led1, led2, led3, led4, state1, state2, state3, state4, aiot_lcd1602, aiot_dht20, tiny_rgb
  aiot_lcd1602.clear()
  aiot_lcd1602.move_to(0, 0)
  aiot_lcd1602.putstr(('S1: ' + str(led1)))
  aiot_lcd1602.move_to(8, 0)
  aiot_lcd1602.putstr(('S2: ' + str(led2)))
  aiot_lcd1602.move_to(0, 1)
  aiot_lcd1602.putstr(('S3: ' + str(led3)))
  aiot_lcd1602.move_to(8, 1)
  aiot_lcd1602.putstr(('S4: ' + str(led4)))

aiot_dht20 = DHT20()

def on_event_timer_callback_a_O_L_h_B():
  global led1, led2, led3, led4, state1, state2, state3, state4
  mqtt.publish('dadn.temp-sensor', (aiot_dht20.dht20_temperature()))
  mqtt.publish('dadn.light-sensor', (round(translate((pin0.read_analog()), 0, 4095, 0, 100))))

event_manager.add_timer_event(5000, on_event_timer_callback_a_O_L_h_B)

# Mô tả hàm này...
def sensor():
  global led1, led2, led3, led4, state1, state2, state3, state4, aiot_lcd1602, aiot_dht20, tiny_rgb
  aiot_dht20.read_dht20()
  print('Temp: ' + str(aiot_dht20.dht20_temperature()))
  print('Humid: ' + str(aiot_dht20.dht20_humidity()))
  print('Light: ' + str(round(translate((pin0.read_analog()), 0, 4095, 0, 100))))

if True:
  display.scroll('cr7')
  mqtt.connect_wifi('HCMUT-MEETING', 'hcmut@meeting')
  mqtt.connect_broker(server='io.adafruit.com', port=1883, username='lamanh3425', password='aio_Pedt14OwRSd0yRhK0U3fQm204nwL')
  led1 = '0'
  led2 = '0'
  led3 = '0'
  led4 = '0'
  state1 = '0'
  state2 = '0'
  state3 = '0'
  state4 = '0'
  aiot_lcd1602.backlight_on()
  mqtt.on_receive_message('dadn.led-1', on_mqtt_message_receive_callback__dadn_led_1_)
  mqtt.on_receive_message('dadn.led-2', on_mqtt_message_receive_callback__dadn_led_2_)
  mqtt.on_receive_message('dadn.led-3', on_mqtt_message_receive_callback__dadn_led_3_)
  mqtt.on_receive_message('dadn.led-4', on_mqtt_message_receive_callback__dadn_led_4_)

while True:
  sensor()
  event_manager.run()
  mqtt.check_message()
  lcd()
  traffic()
  time.sleep_ms(1000)
  time.sleep_ms(10)
