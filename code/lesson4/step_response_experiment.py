"""Lesson 4 — Data Collection Experiment with Sugarcoat."""
from sugarcoat import Crazyflie
import time
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

cf = Crazyflie()
log = []


def record(msg):
    p = msg.pose.position
    log.append({'t': time.time(), 'x': p.x, 'y': p.y, 'z': p.z})


cf.on_pose(record)

# --- Experiment: vertical step response ---
cf.takeoff(height=0.3, duration=2.0)
time.sleep(3)
cf.go_to(0, 0, 0.8, duration=2.0)
time.sleep(4)
cf.go_to(0, 0, 0.3, duration=2.0)
time.sleep(4)
cf.land(duration=2.0)
time.sleep(3)
cf.shutdown()

# --- Save CSV ---
with open('step_response.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['t', 'x', 'y', 'z'])
    writer.writeheader()
    t0 = log[0]['t']
    for d in log:
        d['t'] -= t0
        writer.writerow({k: f'{v:.4f}' for k, v in d.items()})

# --- Plot ---
ts = [d['t'] for d in log]
zs = [d['z'] for d in log]

plt.figure(figsize=(10, 4))
plt.plot(ts, zs, 'b-', linewidth=1)
plt.xlabel('Time (s)')
plt.ylabel('Z (m)')
plt.title('Vertical Step Response')
plt.grid(True)
plt.tight_layout()
plt.savefig('step_response.png', dpi=150)
print(f'Saved {len(log)} samples to step_response.csv and step_response.png')
