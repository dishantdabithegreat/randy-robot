"""RANDY cloud simulation controller.
Differential-drive movement + basic reactive obstacle avoidance.
This is a simulation controller, not a real-world vehicle controller.
"""
from controller import Robot

robot = Robot()
timestep = int(robot.getBasicTimeStep())

left_motor = robot.getDevice("left wheel motor")
right_motor = robot.getDevice("right wheel motor")
left_motor.setPosition(float("inf"))
right_motor.setPosition(float("inf"))
left_motor.setVelocity(0.0)
right_motor.setVelocity(0.0)

front = robot.getDevice("front distance")
left = robot.getDevice("left distance")
right = robot.getDevice("right distance")
for sensor in (front, left, right):
    sensor.enable(timestep)

MAX_SPEED = 5.0
SAFE_DISTANCE = 500.0

print("RANDY online. Compact mobile robot simulation started.")
print("Behavior: move forward; detect obstacles; turn toward clearer side.")

while robot.step(timestep) != -1:
    f = front.getValue()
    l = left.getValue()
    r = right.getValue()

    if f > SAFE_DISTANCE:
        # Obstacle ahead: rotate toward the side with more clearance.
        if l < r:
            left_motor.setVelocity(-0.65 * MAX_SPEED)
            right_motor.setVelocity(0.65 * MAX_SPEED)
        else:
            left_motor.setVelocity(0.65 * MAX_SPEED)
            right_motor.setVelocity(-0.65 * MAX_SPEED)
    else:
        # Clear path: continue forward, with gentle correction near side obstacles.
        correction = 0.0
        if l > SAFE_DISTANCE:
            correction = -0.25
        elif r > SAFE_DISTANCE:
            correction = 0.25
        left_motor.setVelocity(MAX_SPEED * (1.0 + correction))
        right_motor.setVelocity(MAX_SPEED * (1.0 - correction))
