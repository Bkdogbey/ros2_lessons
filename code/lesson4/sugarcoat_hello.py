"""Lesson 4 — Hello Sugarcoat: Minimal flight script."""
from sugarcoat import Crazyflie
import time

cf = Crazyflie()

print(f'Battery: {cf.get_battery():.2f} V')

cf.takeoff(height=0.5, duration=3.0)
print(f'Hovering at: {cf.get_position()}')
time.sleep(3)

cf.land(duration=3.0)
cf.shutdown()
