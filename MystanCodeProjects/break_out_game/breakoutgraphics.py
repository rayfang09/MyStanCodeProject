"""
stanCode Breakout Project
Adapted from Eric Roberts's Breakout by
Sonja Johnson-Yu, Kylie Jue, Nick Bowman, 
and Jerry Liao.

YOUR DESCRIPTION HERE
把所有介面都初始化然後基本上全部的功能都在這裡
"""

import time
import random
from campy.graphics.gwindow import GWindow
from campy.graphics.gobjects import GOval, GRect, GLabel
from campy.graphics.gimage import GImage
from campy.gui.events.mouse import onmouseclicked, onmousemoved


# Constants
BRICK_SPACING = 5
BRICK_WIDTH   = 40
BRICK_HEIGHT  = 15
BRICK_ROWS    = 10
BRICK_COLS    = 10
BRICK_OFFSET  = 50
BALL_RADIUS   = 10
BALL_DIAMETER = BALL_RADIUS * 2
PADDLE_WIDTH  = 75
PADDLE_HEIGHT = 15
PADDLE_OFFSET = 50
INITIAL_Y_SPEED = 7
MAX_X_SPEED   = 5
HEART_SPACING = 5
HEART_MARGIN  = 10

class BreakoutGraphics:
    def __init__(self,
                 ball_radius=BALL_RADIUS,
                 paddle_width=PADDLE_WIDTH,
                 paddle_height=PADDLE_HEIGHT,
                 paddle_offset=PADDLE_OFFSET,
                 brick_rows=BRICK_ROWS,
                 brick_cols=BRICK_COLS,
                 brick_width=BRICK_WIDTH,
                 brick_height=BRICK_HEIGHT,
                 brick_offset=BRICK_OFFSET,
                 brick_spacing=BRICK_SPACING,
                 title='Breakout'):
        
        # Create a graphical window, with some extra space
        win_w = brick_cols * (brick_width + brick_spacing) - brick_spacing
        win_h = brick_offset + 3 * (brick_rows * (brick_height + brick_spacing) - brick_spacing)
        self.window = GWindow(width=win_w, height=win_h, title=title)


        self._setup_game()

        onmouseclicked(self.handle_click)
        onmousemoved(self.handle_move)

    # 為了可以重複玩遊戲建立這個method
    def _setup_game(self):

        self.window.clear()

        self.mode = None
        self.is_moving = False
        self._dx = self._dy = 0
        self._lives = 0
        self._score = 0
        self.start_time = None
        self.time_label = None
        self.end_label = None
        self.menu_buttons = []
        self.menu_labels  = []
        self.replay_buttons = []
        self.replay_labels  = []

        btn_w, btn_h = 200, 50
        mx = (self.window.width - btn_w) / 2
        my = (self.window.height - btn_h) / 2
        for i, text in enumerate(['Classic', 'Timer']):
            y = my + (i - 0.5) * (btn_h + 20)
            btn = GRect(btn_w, btn_h, x=mx, y=y)
            btn.filled = True
            btn.fill_color = 'lightgray'
            lbl = GLabel(text)
            lbl.font = '-18'
            lbl.x = mx + (btn_w - lbl.width) / 2
            lbl.y = y + (btn_h + lbl.ascent) / 2 - 4
            self.window.add(btn); self.window.add(lbl)
            self.menu_buttons.append(btn)
            self.menu_labels.append(lbl)


        self.paddle = GRect(self.paddle.width, self.paddle.height) if hasattr(self, 'paddle') else GRect(PADDLE_WIDTH, PADDLE_HEIGHT)

        self.paddle.filled = True
        self.paddle.fill_color = 'black'
        self.paddle.x = (self.window.width - self.paddle.width) / 2
        self.paddle.y = self.window.height - PADDLE_OFFSET
        self.window.add(self.paddle)


        self.ball = GOval(BALL_DIAMETER, BALL_DIAMETER)
        self.ball.filled = True
        self.ball.fill_color = 'black'
        self.set_ball_position()
        self.window.add(self.ball)

 
        self.score_label = GLabel(f"Score: {self._score}")
        self.score_label.font = '-12'
        self.score_label.x = HEART_MARGIN
        self.score_label.y = self.window.height - HEART_MARGIN
        self.window.add(self.score_label)

        #每個顏色都有屬於他的分數
        color_points = {'red':5,'orange':4,'yellow':3,'green':2,'blue':1}
        self.total_bricks = 0
        colors = ['red','orange','yellow','green','blue']
        cidx = same = 0
        for row in range(BRICK_ROWS):
            color = colors[cidx]
            pts = color_points[color]
            for col in range(BRICK_COLS):
                x = col * (BRICK_WIDTH + BRICK_SPACING)
                y = BRICK_OFFSET + row * (BRICK_HEIGHT + BRICK_SPACING)
                brick = GRect(BRICK_WIDTH, BRICK_HEIGHT, x=x, y=y)
                brick.filled = True
                brick.fill_color = color
                brick.color = color
                brick.point = pts
                self.window.add(brick)
                self.total_bricks += 1
            same += 1
            if same == 2:
                same = 0
                cidx = (cidx + 1) % len(colors)

    #球會隨機出現
    def set_ball_position(self):
        bricks_bottom = BRICK_OFFSET + BRICK_ROWS * (BRICK_HEIGHT + BRICK_SPACING) - BRICK_SPACING
        paddle_top = self.paddle.y
        while True:
            x = random.randint(0, self.window.width - self.ball.width)
            y = random.randint(0, self.window.height - self.ball.height)
            if bricks_bottom <= y <= paddle_top - self.ball.height:
                break
        self.ball.x, self.ball.y = x, y

    #啟動球也是他的速度
    def set_ball_velocity(self):
        self.__dx = random.randint(1, MAX_X_SPEED)
        self.__dy = INITIAL_Y_SPEED
        if random.random() > 0.5:
            self.__dx = -self.__dx

    #如果選擇計時模式才會出現
    def update_timer(self):
        if self.mode == 'timer' and self.is_moving and self.start_time is not None:
            elapsed = int(time.time() - self.start_time)
            self.time_label.text = f"Time: {elapsed}s"

    
    def handle_move(self, event):
        new_x = event.x - self.paddle.width / 2
        if new_x < 0:
            new_x = 0
        if new_x + self.paddle.width > self.window.width:
            new_x = self.window.width - self.paddle.width
        self.paddle.x = new_x

    def handle_click(self, event):
            
        if self.is_game_over():
            return

        if self.mode is None:
            obj = self.window.get_object_at(event.x, event.y)
            if obj in (self.menu_buttons[0], self.menu_labels[0]):
                self.mode = 'classic'
            elif obj in (self.menu_buttons[1], self.menu_labels[1]):
                self.mode = 'timer'
            else:
                return
            
            for b in self.menu_buttons: self.window.remove(b)
            for l in self.menu_labels:  self.window.remove(l)
            # timer模式 增加timer label
            if self.mode == 'timer':
                self.start_time = None
                self.time_label = GLabel("Time: 0s")
                self.time_label.font = '-12'
                self.time_label.x = self.window.width - HEART_MARGIN - self.time_label.width
                self.time_label.y = HEART_MARGIN + self.time_label.ascent
                self.window.add(self.time_label)
            self._add_start_button()
            return

        if not self.is_moving:
            if hasattr(self, 'start_button') and self.start_button:
                obj = self.window.get_object_at(event.x, event.y)
                if obj in (self.start_button, self.start_label):
                    # 移除按鈕
                    self.window.remove(self.start_button)
                    self.window.remove(self.start_label)
                    del self.start_button, self.start_label
                    # 啟動計時
                    if self.mode == 'timer' and self.start_time is None:
                        self.start_time = time.time()
                    # 啟動
                    self.set_ball_velocity()
                    self.is_moving = True
            else:
                if self.mode == 'timer' and self.start_time is None:
                    self.start_time = time.time()
                self.set_ball_velocity()
                self.is_moving = True

    #不管有沒有成功都會把舊的先清掉再創建出新的
    def set_lives(self, lives):
        prev = self._lives
        self._lives = lives
        temp = GImage('heart.png')
        w, h = temp.width, temp.height
        for i in range(prev):
            x = self.window.width - HEART_MARGIN - (i+1)*w - i*HEART_SPACING
            y = self.window.height - HEART_MARGIN - h
            obj = self.window.get_object_at(x + w/2, y + h/2)
            if obj and isinstance(obj, GImage):
                self.window.remove(obj)
        for i in range(self._lives):
            heart = GImage('heart.png')
            x = self.window.width - HEART_MARGIN - (i+1)*w - i*HEART_SPACING
            y = self.window.height - HEART_MARGIN - h
            self.window.add(heart, x, y)

    def increment_score(self, pts):
        self._score += pts
        self.score_label.text = f"Score: {self._score}"

    def hit_the_bricks(self):
        if self.total_bricks > 0:
            self.total_bricks -= 1
            if self.total_bricks == 0:
                self._show_end_label('Victory!')

    def lose_life(self):
        if self._lives > 0:
            self.set_lives(self._lives - 1)
            if self._lives == 0:
                self._show_end_label('Failed!')


    def _show_end_label(self, text):
        if self.end_label: return
        label = GLabel(text)
        label.font = '-24'
        label.x = (self.window.width - label.width) / 2
        label.y = (self.window.height + label.ascent) / 2
        self.window.add(label)
        self.end_label = label
        self.is_moving = False

    def is_victory(self):
        return self.total_bricks <= 0

    def is_defeat(self):
        return self._lives <= 0

    def is_game_over(self):
        if self.is_victory():
            self._show_end_label('Victory!')
            return True
        if self.is_defeat():
            self._show_end_label('Failed!')
            return True
        return False
    
    def _add_start_button(self):
        btn_w, btn_h = 200, 50
        bx = (self.window.width - btn_w) / 2
        by = (self.window.height - btn_h) / 2
        self.start_button = GRect(btn_w, btn_h, x=bx, y=by)
        self.start_button.filled = True
        self.start_button.fill_color = 'lightgray'
        self.window.add(self.start_button)
        self.start_label = GLabel('Click to Start')
        self.start_label.font = '-18'
        self.start_label.x = bx + (btn_w - self.start_label.width) / 2
        self.start_label.y = by + (btn_h + self.start_label.ascent) / 2 - 4
        self.window.add(self.start_label)

    def reset_game(self):
        self._setup_game()

    def get_ball(self):      
        return self.ball
    def get_paddle(self):    
        return self.paddle
    def get_window(self):    
        return self.window
    def get_velocity(self):  
        return self.__dx, self.__dy
    def set_velocity(self, dx, dy):  
        self.__dx, self.__dy = dx, dy
    def get_lives(self):     
        return self._lives
    def get_score(self):     
        return self._score
    def get_total_bricks(self): 
        return self.total_bricks
