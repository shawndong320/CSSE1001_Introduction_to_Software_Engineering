import tkinter as tk
from tkinter import messagebox, filedialog
from typing import Callable
from model import SokobanModel, Tile, Entity
from a2_support import *
from a3_support import *


# Write your classes and functions here
class FancyGameView(AbstractGrid):
    """
    The FancyGameView is a grid displaying the game map
    (e.g. all tiles and entities, including the player).
    """

    def __init__(self, master: tk.Frame | tk.Tk, dimensions: tuple[int, int],
                 size: tuple[int, int], **kwargs) -> None:
        """
         Sets up the FancyGameView to be an AbstractGrid with the appropriate
         dimensions and size, and creates an instance attribute of an empty
         dictionary to be used as an image cache.
        :param master: master
        :param dimensions: dimensions
        :param size: size
        :param kwargs: kwargs
        """
        #
        self.sokoban_model = kwargs.pop("sokoban_model")
        super(FancyGameView, self).__init__(master, dimensions, size, **kwargs)
        #  creates an instance attribute of an empty dictionary
        #  to be used as an image cache.
        self.image_cache = {}

    def display(self, maze: Grid, entities: Entities,
                player_position: Position):
        """
        Clears the game view, then creates
        (on the FancyGameView instance itself)
        the images for the tiles and entities.
        :param maze: maze
        :param entities: entities
        :param player_position: player_position
        :return:
        """
        # Clears the game view
        self.clear()
        #
        # • Basic tile display
        for i, row in enumerate(maze):
            for j, tile_type in enumerate(row):
                if tile_type.TYPE == WALL:
                    path = 'images/W.png'
                elif tile_type.TYPE == FLOOR:
                    path = 'images/Floor.png'
                elif tile_type.TYPE == GOAL:
                    path = 'images/G.png'
                else:
                    print("no know tile type!!!")
                image = get_image(path, self.get_cell_size(), self.image_cache)
                x_min, y_min, x_max, y_max = self.get_bbox((i, j))
                self.create_image((x_min, y_min), image=image, anchor=tk.NW)
        # • Entities (incl. player) display on top of tiles. Annotating
        # strength value on crates.
        for position, entity in entities.items():
            filename = entity.TYPE[0]
            path = f"images/{filename}.png"
            image = get_image(path, self.get_cell_size(), self.image_cache)
            x_min, y_min, x_max, y_max = self.get_bbox(position)
            self.create_image((x_min, y_min), image=image, anchor=tk.NW)
        #
        path = 'images/P.png'
        image = get_image(path, self.get_cell_size(), self.image_cache)
        x_min, y_min, x_max, y_max = self.get_bbox(player_position)
        self.create_image((x_min, y_min), image=image, anchor=tk.NW)
        # • Player movement
        # • Player win / loss
        status = self.sokoban_model.has_won()
        if status is True:
            messagebox.askokcancel('tips', 'You won! Play again?')


class FancyStatsView(AbstractGrid):
    """
     It is a grid with 3 rows and 3 columns. The top row displays the text
     ‘Player Stats’ in a bold font
     in the second column.
    """

    def __init__(self, master: tk.Tk | tk.Frame) -> None:
        """
        Sets up this FancyStatsView to be an AbstractGrid with the appropriate
        number of rows and columns,
        and the appropriate width and height (see a3 support.py).
        :param master: master
        """
        self.dimensions = (3, 3)
        self.size = (MAZE_SIZE + SHOP_WIDTH, STATS_HEIGHT)
        super(FancyStatsView, self).__init__(master, dimensions=self.dimensions,
                                             size=self.size)  # bg='#FFFFFF',

    def draw_stats(self, moves_remaining: int, strength: int,
                   money: int) -> None:
        """
        Clears the FancyStatsView and redraws it to display the provided moves
        remaining, strength, and money. E.g. in Figure 3, this method was called
         with moves remaining = 10, strength = 4, and money = 7.
        :param moves_remaining: moves_remaining
        :param strength: strength
        :param money: money
        :return:
        """
        self.clear()
        #
        self.create_text(300, 5, text="Player Stats", anchor=tk.N,
                         font=TITLE_FONT)
        #
        self.create_text(150, 30, text="Moves remaining:", anchor=tk.N)
        self.create_text(300, 30, text="Strength:", anchor=tk.N)
        self.create_text(550, 30, text="Money:", anchor=tk.N)
        #
        self.create_text(150, 50, text=moves_remaining, anchor=tk.N)
        self.create_text(300, 50, text=strength, anchor=tk.N)
        self.create_text(550, 50, text="${}".format(money), anchor=tk.N)


class Shop(tk.Frame):
    """
    Shop should inherit from tk.Frame. The Shop is a frame displaying relevant
    information and
    buttons for all the buyable items in the game (see the get shop items method
    in SokobanModel).
    """

    def __init__(self, master: tk.Frame) -> None:
        """
        Sets up the shop to act like a tk.Frame and to have a title label at
        the top in bold font.
        Note that you are not required to create the item frames and internal
        widgets here.
        :param master: master
        """
        width = SHOP_WIDTH - 20
        height = MAZE_SIZE
        super(Shop, self).__init__(master, width=width,
                                   height=height)  # bg='#d68f54'
        self.title_label = tk.Label(self, text="Shop", font=TITLE_FONT,
                                    justify=tk.CENTER)
        #
        self.title_label.grid(row=0, column=0, columnspan=2, padx='0px',
                              pady='0px', sticky=tk.N)
        #
        self.callback1 = None
        self.callback2 = None
        self.callback3 = None
        #
        self.s_label = None
        self.m_label = None
        self.f_label = None
        #
        self.s_button = None
        self.m_button = None
        self.f_button = None
        #
        self.frame = tk.Frame(self)
        self.frame.grid(row=0, column=0)

    def create_buyable_item(self, item: str, amount: int,
                            callback: Callable[[], None]) -> None:
        """
        Create a new item in this shop. That is, this method creates a new
        frame within
        the shop frame and then creates a label and button within that child
        frame. The button
        should be bound to the provided callback.
        :param item: item
        :param amount: amount
        :param callback: callback
        :return:
        """

        # if item == STRENGTH_POTION:
        if item == "Strength Potion":
            text = "Strength Potion"
            row = 1
            self.callback1 = callback
            self.s_label = tk.Label(self.frame, text=f"{text}: ${amount}",
                                    justify=tk.CENTER)
            self.s_label.grid(row=row, column=0, padx='1px', pady='1px',
                              sticky=tk.N)
            self.s_button = tk.Button(self.frame, text='Buy', padx='0px', pady='0px',
                                      command=self.callback1)
            self.s_button.grid(row=row, column=1,
                               sticky=tk.N)
            # self.bind("<ButtonPress-1>",
            # lambda event: self.handler_args(event, item_name))
            self.s_label.bind("<ButtonPress-1>",
                              lambda event: self.handler_args(event, item))
        # elif item == MOVE_POTION:
        elif item == "Move Potion":
            text = "Move Potion"
            row = 2
            self.callback2 = callback
            self.m_label = tk.Label(self.frame, text=f"{text}: ${amount}",
                                    justify=tk.CENTER)
            self.m_label.grid(row=row, column=0, padx='1px', pady='1px',
                              sticky=tk.N)
            self.m_button = tk.Button(self.frame, text='Buy', padx='0px', pady='0px',
                                      command=self.callback2)
            self.m_button.grid(row=row, column=1,
                               sticky=tk.N)
            self.m_label.bind("<ButtonPress-1>",
                              lambda event: self.handler_args(event, item))
        else:
            text = "Fancy Potion"
            row = 3
            self.callback3 = callback
            self.f_label = tk.Label(self.frame, text=f"{text}: ${amount}",
                                    justify=tk.CENTER)
            self.f_label.grid(row=row, column=0, padx='1px', pady='1px',
                              sticky=tk.N)
            self.f_button = tk.Button(self.frame, text='Buy', padx='0px', pady='0px',
                                      command=self.callback3)
            self.f_button.grid(row=row, column=1,
                               sticky=tk.N)
            # self.bind("<ButtonPress-1>",
            # lambda event: self.handler_args(event, item_name))
            self.f_label.bind("<ButtonPress-1>",
                              lambda event: self.handler_args(event, item))

    def handler_args(self, event, item):
        if item == STRENGTH_POTION:
            self.callback1()
        elif item == MOVE_POTION:
            self.callback2()
        else:
            self.callback3()


class FancySokobanView(AbstractGrid):
    """
    The FancySokobanView class provides a wrapper around the smaller
     GUI components you have
    just built, and provides methods through which the controller can update
    these components.
    """

    def __init__(self, master: tk.Tk, dimensions: tuple[int, int],
                 size: tuple[int, int]) -> None:
        """
        Sets up a new FancySokobanView instance. This includes creating the
        title
        banner, setting the title on the window, and instantiating and packing
        the three widgets
        described earlier in this task sheet.
        :param master: master
        :param dimensions: dimensions
        :param size: size
        """
        # 1. Create the window, ensure it displays when the program
        # is run and set its title
        width = MAZE_SIZE + SHOP_WIDTH
        height = BANNER_HEIGHT + MAZE_SIZE + STATS_HEIGHT
        master.geometry(f"{width}x{height}")
        # set title
        master.title("Extra Fancy Sokoban")
        # 2. Title banner: Render the title banner at the top of the window.
        self.banner_image = get_image(image_name='images/banner.png',
                                      size=(
                                          MAZE_SIZE + SHOP_WIDTH,
                                          BANNER_HEIGHT))
        self.banner_label = tk.Label(master, image=self.banner_image)
        self.banner_label.grid(row=0, column=0, columnspan=2, sticky=tk.S,
                               padx='0px',
                               pady='0px')  # sticky="center"
        #
        self.image_cache = []
        #
        # 5. Shop
        self.shop = Shop(master)
        self.shop.grid(row=1, column=1, sticky=tk.NW)
        #

    def display_game(self, maze: Grid, entities: Entities,
                     player_position: Position) -> None:
        """
        Clears and redraws the game view.
        :param maze: maze
        :param entities: entities
        :param player_position: player position
        :return: None
        """
        self.clear()
        #
        # • Basic tile display
        for i, row in enumerate(maze):
            for j, tile_type in enumerate(row):
                if tile_type.TYPE == WALL:
                    path = 'images/W.png'
                elif tile_type.TYPE == FLOOR:
                    path = 'images/Floor.png'
                elif tile_type.TYPE == GOAL:
                    path = 'images/G.png'
                else:
                    print("no know tile type!!!")
                image = get_image(path, self.get_cell_size(), self.image_cache)
                x_min, y_min, x_max, y_max = self.get_bbox((i, j))
                self.create_image((x_min, y_min), image=image, anchor=tk.NW)
        # • Entities (incl. player) display on top of tiles. Annotating
        # strength value on crates.
        for position, entity in entities.items():
            filename = entity.TYPE[0]
            path = f"images/{filename}.png"
            image = get_image(path, self.get_cell_size(), self.image_cache)
            x_min, y_min, x_max, y_max = self.get_bbox(position)
            self.create_image((x_min, y_min), image=image, anchor=tk.NW)
        #
        path = 'images/P.png'
        image = get_image(path, self.get_cell_size(), self.image_cache)
        x_min, y_min, x_max, y_max = self.get_bbox(player_position)
        self.create_image((x_min, y_min), image=image, anchor=tk.NW)
        # • Player movement
        # • Player win / loss
        status = self.sokoban_model.has_won()
        if status is True:
            messagebox.askokcancel('tips', 'You won! Play again?')

    def display_stats(self, moves: int, strength: int, money: int) -> None:
        """
        Clears and redraws the stats view.
        :param moves: moves
        :param strength: strength
        :param money: money
        :return: None
        """
        self.clear()
        #
        self.create_text(300, 5, text="Player Stats", anchor=tk.N,
                         font=TITLE_FONT)
        #
        self.create_text(150, 30, text="Moves remaining:", anchor=tk.N)
        self.create_text(300, 30, text="Strength:", anchor=tk.N)
        self.create_text(550, 30, text="Money:", anchor=tk.N)
        #
        self.create_text(150, 50, text=moves, anchor=tk.N)
        self.create_text(300, 50, text=strength, anchor=tk.N)
        self.create_text(550, 50, text="${}".format(money), anchor=tk.N)

    def create_shop_items(self,
                          shop_items: dict[str, int],
                          button_callback: Callable[[str], None]
                                           | None = None) -> None:
        """
         Creates all the buyable items in the shop. shop items maps item id’s
         (result of calling get type on the item entity) to price.
        :param shop_items: shop_items
        :param button_callback: button_callback
        :return:
        """
        for item, amount in shop_items.items():
            if item == STRENGTH_POTION:
                text = "Strength Potion"
            elif item == MOVE_POTION:
                text = "Move Potion"
            else:
                text = "Fancy Potion"
            self.shop.create_buyable_item(text, amount,
                                          lambda text=item: button_callback(
                                              text))


class ExtraFancySokoban:
    """
    ExtraFancySokoban is the controller class for the overall game.
    """

    def __init__(self, root: tk.Tk, maze_file: str) -> None:
        """
        Sets up the ExtraFancySokoban instance.
        :param root: tk
        :param maze_file: maze file
        """
        self.root = root
        self.maze_file = maze_file
        # 1. Take an item id as a parameter  TODO
        # 2. Tells the model to attempt to buy that item TODO
        # 3. Tells the entire view to redraw TODO

        self.sokoban_model = SokobanModel(maze_file)
        self.sokoban_model.reset()
        self.dimensions = self.sokoban_model.get_dimensions()
        # 2. FancySokobanView
        size = (MAZE_SIZE + SHOP_WIDTH,
                BANNER_HEIGHT + MAZE_SIZE + STATS_HEIGHT)
        self.fancy_sokoban_view = FancySokobanView(root, self.dimensions, size)
        self.shop_items = self.sokoban_model.get_shop_items()
        self.fancy_sokoban_view.create_shop_items(self.shop_items,
                                                  self.potion_callback)

        # 3. FancyGameView:
        self.fancy_game_view = FancyGameView(root, self.dimensions,
                                             (MAZE_SIZE, MAZE_SIZE),
                                             sokoban_model=self.sokoban_model)
        self.fancy_game_view.grid(row=1, column=0,
                                  sticky=tk.W)
        # 4. FancyStatsView:
        self.fancy_stats_view = FancyStatsView(root)
        self.fancy_stats_view.grid(row=2, column=0, columnspan=2)
        # # 5. Shop
        # self.shop = Shop(root)
        # self.shop.grid(row=1, column=1, sticky=tk.NW)
        # self.shop_items = self.sokoban_model.get_shop_items()
        # for item, amount in self.shop_items.items():
        #     if item == STRENGTH_POTION:
        #         callback = self.strength_potion_callback
        #     elif item == MOVE_POTION:
        #         callback = self.move_potion_callback
        #     else:
        #         callback = self.fancy_potion_callback
        #     self.shop.create_buyable_item(item=item, amount=amount,
        #                                   callback=callback)
        # 6. Bind handle keypress
        self.root.bind("<Key>", self.handle_keypress)
        # 7. File Menu
        menu = tk.Menu(root)
        file_menu = tk.Menu(menu, tearoff=False)
        file_menu.add_command(label="Save",
                              command=lambda: maze_save(self, root))
        file_menu.add_command(label="Load",
                              command=lambda: maze_load(self, root))
        menu.add_cascade(label="File", menu=file_menu)
        root.config(menu=menu)
        #
        self.redraw()

    def redraw(self):
        """
        Redraws the game view and stats view based on the current model state.
        :return: None
        """
        # 1. FancyGameView
        maze = self.sokoban_model.get_maze()
        entities = self.sokoban_model.get_entities()
        player_position = self.sokoban_model.get_player_position()
        self.fancy_game_view.display(maze=maze, entities=entities,
                                     player_position=player_position)
        # 2. FancyStatsView:
        moves_remaining = self.sokoban_model.get_player_moves_remaining()
        strength = self.sokoban_model.get_player_strength()
        money = self.sokoban_model.get_player_money()
        self.fancy_stats_view.draw_stats(moves_remaining, strength, money)

    def handle_keypress(self, event: tk.Event) -> None:
        """
        An event handler to be called when a keypress event occurs.
        :param event: event
        :return: None
        """
        # print(event.char)
        if self.sokoban_model.get_player_moves_remaining() <= 0:
            return
        status = self.sokoban_model.attempt_move(event.char)
        print("move status:", status)
        #
        self.redraw()

    def potion_callback(self, item_potion):
        print(item_potion)
        print("dddd")
        if item_potion == STRENGTH_POTION:
            self.strength_potion_callback()
        elif item_potion == MOVE_POTION:
            self.move_potion_callback()
        else:
            self.fancy_potion_callback()

    def strength_potion_callback(self):
        """
        callback function
        :return:
        """
        print("strength_potion_callback")
        status = self.sokoban_model.attempt_purchase(STRENGTH_POTION)
        print(status)
        self.redraw()

    def move_potion_callback(self):
        print("move_potion_callback")
        status = self.sokoban_model.attempt_purchase(MOVE_POTION)
        print(status)
        self.redraw()

    def fancy_potion_callback(self):
        print("fancy_potion_callback")
        status = self.sokoban_model.attempt_purchase(FANCY_POTION)
        print(status)
        self.redraw()


def maze_load(extra_fancy_sokoban, root):
    """
    load maze
    :param extra_fancy_sokoban:
    :param root:
    :return:
    """
    selected_file_path = tk.filedialog.askopenfilename()
    print(selected_file_path)
    #
    ExtraFancySokoban(root, selected_file_path)


def maze_save(extra_fancy_sokoban, root):
    """
    save maze
    :param extra_fancy_sokoban:
    :param root:
    :return:
    """
    file_path = tk.filedialog.asksaveasfilename()
    print(file_path)
    with open(file_path, "w") as f:
        sokoban_model = extra_fancy_sokoban.sokoban_model
        player_info = f"{sokoban_model.get_player_moves_remaining()} " \
                      f"{sokoban_model.get_player_strength()}"
        f.write(player_info)
        f.write("\n")
        #
        maze_info = ""
        maze_list = sokoban_model.get_maze()
        # insert player position
        row, col = sokoban_model.get_player_position()
        maze_list[row][col] = PLAYER
        # insert entity info
        entities = sokoban_model.get_entities()
        for (row, col), e in entities.items():
            maze_list[row][col] = e
        # write to file
        for m_list in maze_list:
            for m in m_list:
                if isinstance(m, str):
                    maze_info += m
                else:
                    if m.TYPE == CRATE:
                        m.TYPE = "3"
                    maze_info += m.TYPE
            maze_info += "\n"
        f.write(maze_info)


def play_game(root: tk.Tk, maze_file: str) -> None:
    """
    Construct the controller instance using the given maze file and the root
    tk.Tk parameter.
    :param root: root tk
    :param maze_file: maze_file
    :return: None
    """
    extra_fancy_sokoban = ExtraFancySokoban(root, maze_file)
    #
    extra_fancy_sokoban.root.mainloop()


def main() -> None:
    """ The main function. """
    # Write your main code here
    root = tk.Tk()
    maze_file = "maze_files/coin_maze.txt"
    play_game(root, maze_file)


if __name__ == "__main__":
    main()
