"""
File: babygraphics.py
Name: Ray
--------------------------------
SC101 Baby Names Project
Adapted from Nick Parlante's Baby Names assignment by
Jerry Liao.
"""

import tkinter
import babynames
import babygraphicsgui as gui

FILENAMES = [
    'data/full/baby-1900.txt', 'data/full/baby-1910.txt',
    'data/full/baby-1920.txt', 'data/full/baby-1930.txt',
    'data/full/baby-1940.txt', 'data/full/baby-1950.txt',
    'data/full/baby-1960.txt', 'data/full/baby-1970.txt',
    'data/full/baby-1980.txt', 'data/full/baby-1990.txt',
    'data/full/baby-2000.txt', 'data/full/baby-2010.txt',
    'data/full/baby-2020.txt'
]
CANVAS_WIDTH = 1080
CANVAS_HEIGHT = 600
YEARS = [1900, 1910, 1920, 1930, 1940, 1950,
         1960, 1970, 1980, 1990, 2000, 2010, 2020]
GRAPH_MARGIN_SIZE = 20
COLORS = ['red', 'purple', 'green', 'blue']
TEXT_DX = 2
LINE_WIDTH = 2
MAX_RANK = 1000


def get_x_coordinate(width, year_index):
    """
    Given the width of the canvas and the index of the current year
    in the YEARS list, returns the x coordinate of the vertical
    line associated with that year.

    Input:
        width (int): The width of the canvas
        year_index (int): The index where the current year is in the YEARS list
    Returns:
        x_coordinate (int): The x coordinate of the vertical line associated
                            with the current year.
    """
    drawable_width = width - 2 * GRAPH_MARGIN_SIZE
    gap = drawable_width / len(YEARS)
    x = GRAPH_MARGIN_SIZE + year_index * gap
    return int(x)


def draw_fixed_lines(canvas):
    """
    Draws the fixed background lines on the canvas.

    Input:
        canvas (Tkinter Canvas): The canvas on which we are drawing.
    """
    canvas.delete('all')            # delete all existing lines from the canvas

    # 上水平線
    canvas.create_line(
        GRAPH_MARGIN_SIZE,
        GRAPH_MARGIN_SIZE,
        CANVAS_WIDTH - GRAPH_MARGIN_SIZE,
        GRAPH_MARGIN_SIZE,
        width=LINE_WIDTH
    )

    # 下水平線
    canvas.create_line(
        GRAPH_MARGIN_SIZE,
        CANVAS_HEIGHT - GRAPH_MARGIN_SIZE,
        CANVAS_WIDTH - GRAPH_MARGIN_SIZE,
        CANVAS_HEIGHT - GRAPH_MARGIN_SIZE,
        width=LINE_WIDTH
    )

    for i, year in enumerate(YEARS):
        x = get_x_coordinate(CANVAS_WIDTH, i)
        canvas.create_line(x, 0, x, CANVAS_HEIGHT, width=LINE_WIDTH)
        canvas.create_text(
            x + TEXT_DX,
            CANVAS_HEIGHT - GRAPH_MARGIN_SIZE,
            text=str(year),
            anchor=tkinter.NW
        )


def draw_names(canvas, name_data, lookup_names):
    """
    Given a dict of baby name data and a list of name, plots
    the historical trend of those names onto the canvas.

    Input:
        canvas (Tkinter Canvas): The canvas on which we are drawing.
        name_data (dict): Dictionary holding baby name data
        lookup_names (List[str]): A list of names whose data you want to plot

    Returns:
        This function does not return any value.
    """
    draw_fixed_lines(canvas)        # draw the fixed background grid

    for index, name in enumerate(lookup_names):

        color = COLORS[index % len(COLORS)]
        prev_x = prev_y = None

        for year_idx, year in enumerate(YEARS):
            x = get_x_coordinate(CANVAS_WIDTH, year_idx)
            year_str = str(year)

            # 不存在就用 "*" 代替
            if name in name_data and year_str in name_data[name]:
                rank = name_data[name][year_str]
                y = GRAPH_MARGIN_SIZE + (int(rank) / MAX_RANK) * (CANVAS_HEIGHT - 2 * GRAPH_MARGIN_SIZE)
                label = f"{name} {rank}"
            else:
                y = CANVAS_HEIGHT - GRAPH_MARGIN_SIZE
                label = f"{name} *"

            # 連線
            if prev_x is not None and prev_y is not None:
                canvas.create_line(
                    prev_x, prev_y, x, y,
                    width=LINE_WIDTH, fill=color
                )

            canvas.create_text(
                x + TEXT_DX, y,
                text=label,
                anchor='sw',
                fill=color
            )

            prev_x, prev_y = x, y


# main() code is provided, feel free to read through it but DO NOT MODIFY
def main():
    # Load data
    name_data = babynames.read_files(FILENAMES)

    # Create the window and the canvas
    top = tkinter.Tk()
    top.wm_title('Baby Names')
    canvas = gui.make_gui(top, CANVAS_WIDTH, CANVAS_HEIGHT, name_data, draw_names, babynames.search_names)

    # Call draw_fixed_lines() once at startup so we have the lines
    # even before the user types anything.
    draw_fixed_lines(canvas)

    # This line starts the graphical loop that is responsible for
    # processing user interactions and plotting data
    top.mainloop()


if __name__ == '__main__':
    main()
