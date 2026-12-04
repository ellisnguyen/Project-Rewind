#   Authored by Ellis Nguyen
#   12/2/26
#   Parses the arugment information and runs the game


import time
from . import joystick
from . import lcdDisplay as lcd
from . import game
from . import LevelReader as lvl
import gpiozero as GPIO
from argparse import ArgumentParser


#   This method parses any arguments and loads the cooresponding information, instantiates the game, 
#   joystick, and button, and enters the main game loop
#   The method also handles any clean up after the loop ends.
def main():                                                                 
    try:
        parser = ArgumentParser(description='Project Rewind Game')          #   Optional flags for the user to set speed and level
        parser.add_argument('-l', '--level',
                            default='pr-rewind/levels/level1.csv',
                            action = 'store',
                            help='path/to/level')
        parser.add_argument('-s',
                            '--speed',
                            default = 0.4,
                            type = float,
                            action='store',
                            help="Set the speed of the game.")


        args = parser.parse_args()                                          #   Parse all information that needs to be loaded and send it to
        lr = lvl.LevelReader(args.level)                                    #   to game.py so that it's ready to start
        game.speed = args.speed
        game.load(lr.row1,lr.row2)
        game.is_restarting = False

        lcd.display_init()                                                  #   Instantiate LCD and joystick
        js = joystick.Joystick()
        js.start()

        game.countdown()                                                    #   Starts the game
        game.scroll()
        game.monitor_button()

        #   Main game loop. Will repeatedly get the character information and update the display
        while True:
            game.char_pos(js.POS)
            game.msg()
            game.send()

    except KeyboardInterrupt:                                               #   Stops the joystick and game
        if js is not None:
            js.stop()
        game.stop()
        
    finally:                                                                #   Cleans up LCD. Doesn't always work. The time.sleep()
        time.sleep(1)
        lcd.lcd_cleanup()                                                   #   is used to prevent cases in which a message is sent after
                                                                            #   the lcd cleans itself up.

if __name__ == "__main__":
    main()