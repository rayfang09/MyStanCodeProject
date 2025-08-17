"""
File: Rowlet
Name:Ray
----------------------
Pokemon is one of my favorate anime since I was elementry.
I like Rowlet a lot, it is a little silly and lazy, and it can sleep for whole day.
One of my dream is to catch Rowlet as a pet and start sleeping together.
"""

from campy.graphics.gobjects import GOval, GRect, GPolygon, GLabel
from campy.graphics.gwindow import GWindow
from campy.graphics.gcolor import GColor


def main():

    window = GWindow(600, 600)

    # 耳
    ear_left = GPolygon()
    ear_left.add_vertex((210, 110))
    ear_left.add_vertex((280, 80))
    ear_left.add_vertex((230, 40))
    ear_left.filled = True
    ear_left.fill_color = 'saddlebrown'
    ear_left.color = 'saddlebrown'
    window.add(ear_left)

    ear_right = GPolygon()
    ear_right.add_vertex((340, 80))
    ear_right.add_vertex((400, 110))
    ear_right.add_vertex((370, 40))
    ear_right.filled = True
    ear_right.fill_color = 'saddlebrown'
    ear_right.color = 'saddlebrown'
    window.add(ear_right)


    # 身體
    body = GOval(250, 280, x=175, y=150)
    body.filled = True
    body.fill_color = 'saddlebrown'
    window.add(body)

    body2 = GOval(200, 170, x=200, y=259)
    body2.filled = True
    body2.fill_color = 'khaki'
    body2.color = 'khaki'
    window.add(body2)
    

    # 翅膀
    wing_left = GOval(100, 200, x=150, y=200)
    wing_left.filled = True
    wing_left.fill_color = GColor(100, 96, 73)
    wing_left.color = GColor(100, 96, 73)
    window.add(wing_left)

    wing_left2 = GOval(50, 170, x=150, y=220)
    wing_left2.filled = True
    wing_left2.fill_color = GColor(117, 102, 78) 
    wing_left2.color = GColor(117, 102, 78) 
    window.add(wing_left2)

    wing_right = GOval(100, 200, x=350, y=200)
    wing_right.filled = True
    wing_right.fill_color = GColor(100, 96, 73)
    wing_right.color = GColor(100, 96, 73)
    window.add(wing_right)

    wing_right2 = GOval(50, 170, x=400, y=220)
    wing_right2.filled = True
    wing_right2.fill_color = GColor(117, 102, 78) 
    wing_right2.color = GColor(117, 102, 78) 
    window.add(wing_right2)

    # 頭
    head = GOval(220, 180, x=190, y=50)
    head.filled = True
    head.fill_color = 'saddlebrown'
    head.color = 'saddlebrown'
    window.add(head)

    face_left = GOval(140, 120, x=200, y=80)
    face_left.filled = True
    face_left.fill_color = 'khaki'
    face_left.color = 'khaki'
    window.add(face_left)

    face_right = GOval(140, 120, x=260, y=80)
    face_right.filled = True
    face_right.fill_color = 'khaki'
    face_right.color = 'khaki'
    window.add(face_right)

    # 眼睛
    pupil_left = GOval(50, 50, x=225, y=115)
    pupil_left.filled = True
    pupil_left.fill_color = 'black'
    window.add(pupil_left)

    light_left = GOval(20, 20, x=250, y=120)
    light_left.filled = True
    light_left.fill_color = 'white'
    window.add(light_left)

    pupil_right = GOval(50, 50, x=325, y=115)
    pupil_right.filled = True
    pupil_right.fill_color = 'black'
    window.add(pupil_right)

    light_right = GOval(20, 20, x=350, y=120)
    light_right.filled = True
    light_right.fill_color = 'white'
    window.add(light_right)

    # 嘴巴
    mouth = GPolygon()
    mouth.add_vertex((290, 175))
    mouth.add_vertex((310, 175))
    mouth.add_vertex((300, 185))
    mouth.filled = True
    mouth.fill_color = 'orange'
    mouth.color = 'orange'
    window.add(mouth)
    
    # 腳（小短腳）
    foot1 = GRect(20, 20, x=250, y=420)
    foot1.filled = True
    foot1.fill_color = 'goldenrod'
    window.add(foot1)

    foot2 = GRect(20, 20, x=330, y=420)
    foot2.filled = True
    foot2.fill_color = 'goldenrod'
    window.add(foot2)
    
    # 啾啾
    tie1 = GOval(40, 30, x=260, y=220)
    tie1.filled = True
    tie1.fill_color = 'green'
    tie1.color = 'green'
    window.add(tie1)

    tie2 = GOval(40, 30, x=295, y=220)
    tie2.filled = True
    tie2.fill_color = 'green'
    tie2.color = 'green'
    window.add(tie2)


    name = GLabel("Image Credit: Ray Fang", x=5,y=window._height)
    window.add(name)



if __name__ == '__main__':
    main()
