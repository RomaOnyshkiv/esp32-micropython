from machine import Pin, time_pulse_us
from time import sleep_us, sleep

TRIG_PIN = 5
ECHO_PIN = 18
trigger = Pin(TRIG_PIN, Pin.OUT)
echo = Pin(ECHO_PIN, Pin.IN)

trigger.value(0)
sleep(1)
print("SR04 MicroPython test started")
def get_distance_cm():
    trigger.value(0)
    sleep_us(2)
    trigger.value(1)
    sleep_us(10)
    trigger.value(0)
    duration = time_pulse_us(echo, 1, 30000)
    if duration < 0:
        return None

    distance = (duration * 0.0343) / 2
    return distance

while True:
    distance = get_distance_cm()
    if distance is None:
        print("Distance: out of range / no echo")
    else:
        print("Distance: {:.4f} cm".format(distance))
    sleep(1)