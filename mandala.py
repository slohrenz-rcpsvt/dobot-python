import sys
import os
sys.path.insert(0, os.path.abspath('.'))

from lib.dobot import Dobot
bot = Dobot('COM3')

print('Homing')
bot.home()

print('Unlock the arm and place it on the middle of the paper')
input("Press enter to continue...")

center = bot.get_pose()
print('Center:', center)

bot.move_to_relative(0, 0, 10, 0)
print('Ready to draw')

bot.move_to_relative(0, 0, -10, 0)

bot.interface.set_continous_trajectory_params(200, 200, 200)

print('Draw first circle')
bot.draw_circle(center, 50)

# Move up and then back to the start
bot.move_to_relative(0, 0, 10, 0)
bot.slide_to(center[4], center[5], center[6], center[7])

bot.move_to_relative(0, 0, -10, 0)

print('Draw second circle')
bot.draw_circle(center, 100)

bot.slide_to(center[4], center[5], center[6], center[7])

