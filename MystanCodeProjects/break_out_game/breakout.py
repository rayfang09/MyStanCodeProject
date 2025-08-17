"""
stanCode Breakout Project
Adapted from Eric Roberts's Breakout by
Sonja Johnson-Yu, Kylie Jue, Nick Bowman,
and Jerry Liao.

YOUR DESCRIPTION HERE:
這邊會從BreakoutGraphics拿取資料並判斷球的彈跳以及撞擊到甚麼東西，執行遊戲跟設定一些初始值傳給BreakoutGraphics
"""

from campy.gui.events.timer import pause
from breakoutgraphics import BreakoutGraphics
from campy.graphics.gobjects import GRect

FRAME_RATE = 10         # 100 frames per second
NUM_LIVES = 3			# Number of attempts


def do_the_work(graphics): 
    ball = graphics.get_ball()
    window = graphics.get_window()
    paddle = graphics.get_paddle()
    dx, dy = graphics.get_velocity()

    ball.move(dx, dy) #球的移動

    if ball.x <= 0 or ball.x + ball.width >= window.width: #反彈
        dx = -dx
    if ball.y <= 0:
        dy = -dy

    #Check for Collisions 確定四個頂點有無碰撞
    check_collision = None
    for check_x in (ball.x, ball.x + ball.width):
        for check_y in (ball.y, ball.y + ball.height):
            obj = window.get_object_at(check_x, check_y)
            if obj is paddle or (isinstance(obj, GRect) and obj is not paddle):
                check_collision = obj
                break
        if check_collision:
            break

    if check_collision:
        if check_collision is paddle:
            if dy > 0:
                for check_x in (ball.x, ball.x + ball.width):
                    check_y = ball.y + ball.height
                    if window.get_object_at(check_x, check_y) is paddle:
                        dy = -dy
                        #prevent sticking
                        ball.y = paddle.y - ball.height
                        break
        else:
            window.remove(check_collision)
            graphics.hit_the_bricks()
            graphics.increment_score(check_collision.point)
            
            if graphics.get_total_bricks() <= 0:
                return
            dy = -dy

    graphics.set_velocity(dx, dy)

def main():
    graphics = BreakoutGraphics()
    graphics.set_lives(NUM_LIVES)

    while True:
        pause(FRAME_RATE)
        graphics.update_timer()
        if graphics.is_moving:
            do_the_work(graphics)
            ball = graphics.get_ball()
            window = graphics.get_window()
            if ball.y + ball.height >= window.height:
                graphics.lose_life()
                graphics.set_ball_position()
                graphics.set_velocity(0, 0)
                graphics.is_moving = False
                
            if graphics.is_game_over():
                graphics.get_window().clear()
                graphics.reset_game()
                graphics.set_lives(NUM_LIVES)

        
    # Add the animation loop here!


if __name__ == '__main__':
    main()
