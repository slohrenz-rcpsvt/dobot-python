import sys
import os
import math
sys.path.insert(0, os.path.abspath('.'))

from lib.dobot import Dobot
try:
    bot = Dobot('COM4')
except Exception as e:
    print("Error occurred while initializing Dobot:", e)
    sys.exit(1)
clearance_height = 10

print('Homing')
bot.home()

print('Unlock the arm and place it on the middle of the paper')
input("Press enter to continue...")

center = bot.get_pose()
print('Center:', center)

#bot.move_to_relative(0, 0, 10, 0)
print('Ready to draw')

#bot.move_to_relative(0, 0, -8, 0)

bot.interface.set_continous_trajectory_params(200, 200, 200)
for num_times in range(1):

    for r in range(5, 35, 10):
        for i in range(12):
            a = i * math.pi / 6
            x = center[0] + r * math.cos(a)
            y = center[1] + r * math.sin(a)

            print('Draw circle with radius', r)
            bot.draw_circle((x, y, center[2]), r)
            print('Circle completed')

    print("Draw 12 lines")
    path = []
    for i in range(12):
        a = i * math.pi / 6
        x, y = center[0] + 35 * math.cos(a), center[1] + 35 * math.sin(a)
        print('Count: ', i, 'X: ', x, 'Y: ', y)
        path.append([center[0], center[1], center[2] + clearance_height, center[7]])
        path.append([center[0], center[1], center[2], center[7]])
        path.append([x, y, center[2], center[7]])
        path.append([x, y, center[2] + clearance_height, center[7]])
    bot.follow_path(path)

print('Mandala completed')