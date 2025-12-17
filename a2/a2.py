import tkinter as tk
from tkinter import messagebox, filedialog
from typing import Callable, Optional

from support import *

MOVE_DELTAS = {
    'w': (-1, 0),  # Up
    's': (1, 0),   # Down
    'a': (0, -1),  # Left
    'd': (0, 1),   # Right
    'space': (0, 0)    # Stay in place
}

class Weapon():
    def __init__(self) -> None:
        self._name = 'AbstractWeapon'
        self._symbol = WEAPON_SYMBOL
        self._effect = {}
        self._range = 0

    def get_name(self) -> str:
        return self._name

    def get_symbol(self) -> str:
        return self._symbol

    def get_effect(self) -> dict[str, int]:
        return self._effect

    def get_targets(self, position: Position) -> list[Position]:
        return []

    def __str__(self) -> str:
        return self._name

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}()"


class PoisonDart(Weapon):
    def __init__(self) -> None:
        super().__init__()
        self._name = 'PoisonDart'
        self._symbol = POISON_DART_SYMBOL
        self._effect = {'poison': 2}
        self._range = 2

    def get_targets(self, position: Position) -> list[Position]:
        x, y = position
        targets = []
        for d in range(1, self._range + 1):
            targets.extend([(x - d, y), (x + d, y), (x, y - d), (x, y + d)])
        return targets


class PoisonSword(Weapon):
    def __init__(self) -> None:
        super().__init__()
        self._name = 'PoisonSword'
        self._symbol = POISON_SWORD_SYMBOL
        self._effect = {'damage': 2, 'poison': 1}
        self._range = 1

    def get_targets(self, position: Position) -> list[Position]:
        x, y = position
        targets = [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]
        return targets

class HealingRock(Weapon):
    def __init__(self) -> None:
        super().__init__()
        self._name = 'HealingRock'
        self._symbol = HEALING_ROCK_SYMBOL
        self._effect = {'healing': 2}
        self._range = 2

    def get_targets(self, position: Position) -> list[Position]:
        x, y = position
        targets = []
        for d in range(1, self._range + 1):
            targets.extend([(x - d, y), (x + d, y), (x, y - d), (x, y + d)])
        return targets


class Tile():
    def __init__(self, symbol: str, is_blocking: bool) -> None:
        self._symbol = symbol
        self._is_blocking = is_blocking
        self._weapon: Optional[Weapon] = None

    def is_blocking(self) -> bool:
        return self._is_blocking

    def get_weapon(self) -> Optional[Weapon]:
        return self._weapon

    def set_weapon(self, weapon: Weapon) -> None:
        self._weapon = weapon

    def remove_weapon(self) -> None:
        self._weapon = None

    def __str__(self) -> str:
        return self._symbol

    def __repr__(self) -> str:
        return f"Tile('{self._symbol}', {self._is_blocking})"


def create_tile(symbol: str) -> Tile:
    if symbol == WALL_TILE:
        return Tile(symbol, True)
    elif symbol == GOAL_TILE:
        return Tile(symbol, False)
    elif symbol == FLOOR_TILE:
        return Tile(symbol, False)
    elif symbol in [POISON_DART_SYMBOL, POISON_SWORD_SYMBOL, HEALING_ROCK_SYMBOL]:
        tile = Tile(FLOOR_TILE, False)
        if symbol == POISON_DART_SYMBOL:
            weapon = PoisonDart()
        elif symbol == POISON_SWORD_SYMBOL:
            weapon = PoisonSword()
        elif symbol == HEALING_ROCK_SYMBOL:
            weapon = HealingRock()
        tile.set_weapon(weapon)
        return tile
    else:
        return Tile(FLOOR_TILE, False)

class Entity:
    """An abstract class representing an entity in the game."""
    def __init__(self, max_health: int) -> None:
        self._health = max_health
        self._max_health = max_health
        self._poison = 0
        self._weapon: Optional[Weapon] = None

    def get_symbol(self) -> str:
        return ENTITY_SYMBOL

    def get_name(self) -> str:
        return self.__class__.__name__

    def get_health(self) -> int:
        return self._health

    def get_poison(self) -> int:
        return self._poison

    def get_weapon(self) -> Optional[Weapon]:
        return self._weapon

    def equip(self, weapon: Weapon) -> None:
        self._weapon = weapon

    def get_weapon_targets(self, position: Position) -> list[Position]:
        if self._weapon is not None:
            return self._weapon.get_targets(position)
        else:
            return []

    def get_weapon_effect(self) -> dict[str, int]:
        if self._weapon is not None:
            return self._weapon.get_effect()
        else:
            return {}

    def apply_effects(self, effects: dict[str, int]) -> None:
        if 'damage' in effects:
            self._health -= effects['damage']
            self._health = max(0, min(self._health, self._max_health))
        if 'healing' in effects:
            self._health += effects['healing']
            self._health = max(0, min(self._health, self._max_health))
        if 'poison' in effects:
            self._poison += effects['poison']

    def apply_poison(self) -> None:
        if self._poison > 0:
            self._health -= self._poison
            self._poison = max(0, self._poison - 1)
            self._health = max(0, self._health)

    def is_alive(self) -> bool:
        return self._health > 0

    def __str__(self) -> str:
        return self.get_name()

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self._max_health})"


class Player(Entity):
    def __init__(self, max_health: int) -> None:
        super().__init__(max_health)
        self._name = 'Player'
        self._symbol = 'P'

    def get_name(self) -> str:
        return self._name

    def get_symbol(self) -> str:
        return self._symbol

    def __str__(self) -> str:
        return self.__class__.__name__

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self._max_health})"


class Slug(Entity):
    def __init__(self, max_health: int) -> None:
        super().__init__(max_health)
        self._name = 'Slug'
        self._symbol = "M"
        self._can_move = True

    def choose_move(self, candidates: list[Position],
                    current_position: Position,
                    player_position: Position) -> Position:
        raise NotImplementedError("Slug subclasses must implement a "
                                  "choose_move method.")

    def can_move(self) -> bool:
        return self._can_move

    def end_turn(self) -> None:
        self._can_move = not self._can_move

    def __str__(self) -> str:
        return self.__class__.__name__

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self._max_health})"


class NiceSlug(Slug):
    def __init__(self) -> None:
        super().__init__(10)
        self._name = "NiceSlug"
        self._symbol = "N"
        self._weapon = HealingRock()
        self._max_health = 10

    def choose_move(self, candidates: list[Position],
                    current_position: Position,
                    player_position: Position) -> Position:
        return current_position

    def __str__(self) -> str:
        return self.__class__.__name__

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}()"


class AngrySlug(Slug):
    def __init__(self) -> None:
        super().__init__(5)
        self._name = "AngrySlug"
        self._symbol = "A"
        self._weapon = PoisonSword()

    def euclidean_distance(self, pos1: Position, pos2: Position) -> float:
        return ((pos1[0] - pos2[0]) ** 2 + (pos1[1] - pos2[1]) ** 2) ** 0.5

    def choose_closest_position(self, candidates: list[Position],
                                player_position: Position):
        closest_position = candidates[0]
        closest_distance = self.euclidean_distance(closest_position,
                                                   player_position)

        for pos in candidates[1:]:
            current_distance = self.euclidean_distance(pos, player_position)
            if (current_distance < closest_distance or
                    (current_distance == closest_distance and
                     pos < closest_position)):
                closest_position = pos
                closest_distance = current_distance

        return closest_position

    def choose_move(self, candidates: list[Position],
                    current_position: Position,
                    player_position: Position) -> Position:
        all_positions = candidates + [current_position]
        return self.choose_closest_position(all_positions, player_position)

    def __str__(self) -> str:
        return self.__class__.__name__

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}()"


class ScaredSlug(Slug):
    def __init__(self) -> None:
        super().__init__(3)
        self._name = "ScaredSlug"
        self._symbol = "L"
        self._weapon = PoisonDart()

    def euclidean_distance(self, pos1: Position, pos2: Position) -> float:
        return ((pos1[0] - pos2[0]) ** 2 + (pos1[1] - pos2[1]) ** 2) ** 0.5

    def choose_furthest_position(self, candidates: list[Position],
                                 player_position: Position):
        furthest_position = candidates[0]
        furthest_distance = self.euclidean_distance(furthest_position,
                                                    player_position)

        for pos in candidates[1:]:
            current_distance = self.euclidean_distance(pos, player_position)
            if (current_distance > furthest_distance or
                    (current_distance == furthest_distance and
                     pos > furthest_position)):
                furthest_position = pos
                furthest_distance = current_distance

        return furthest_position

    def choose_move(self, candidates: list[Position],
                    current_position: Position,
                    player_position: Position) -> Position:
        all_positions = candidates + [current_position]
        return self.choose_furthest_position(all_positions, player_position)

    def __str__(self) -> str:
        return self.__class__.__name__

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}()"


class SlugDungeonModel():
    def __init__(self, tiles: list[list[Tile]], slugs: dict[Position, Slug],
                 player: Player, player_position: Position) -> None:
        self._tiles = tiles
        self._slugs = slugs
        self._player = player
        self._player_position = player_position

    def get_tiles(self) -> list[list[Tile]]:
        return self._tiles

    def get_slugs(self) -> dict[Position, Slug]:
        '''print('Slugs:', self._slugs)'''
        dict_slugs = {}
        for k, v in self._slugs.items():
            '''print("key:", k, "val", v)'''
            dict_slugs.update({k: v})

        return dict_slugs

    def get_player(self) -> Player:
        return self._player

    def get_player_position(self) -> Position:
        return self._player_position

    def get_tile(self, position: Position) -> Tile:
        x, y = position
        return self._tiles[x][y]

    def get_dimensions(self) -> tuple[int, int]:
        rows = len(self._tiles)
        cols = len(self._tiles[0])
        return (rows, cols)

    def is_valid_position(self, position: Position) -> bool:
        rows, cols = self.get_dimensions()
        x, y = position
        return 0 <= x < rows and 0 <= y < cols

    def get_valid_slug_positions(self, slug: Slug) -> list[Position]:
        if not slug.can_move():
            return []

        slug_position = next((pos for pos, s in self._slugs.items() if
                              s == slug), None)

        if slug_position is None:
            return []

        x, y = slug_position
        potential_positions = [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]

        valid_positions = [pos for pos in potential_positions
                           if self.is_valid_position(pos) and
                           not self.get_tile(pos).is_blocking() and
                           pos not in self._slugs]

        valid_positions.append(slug_position)
        return valid_positions

    def perform_attack(self, entity: Entity, position: Position) -> None:
        weapon = entity.get_weapon()
        if weapon is None:
            return

        targets = weapon.get_targets(position)
        for target_pos in targets:
            if self.is_valid_position(target_pos):
                if isinstance(entity, Slug):
                    if target_pos == self._player_position:
                        self._player.apply_effects(weapon.get_effect())
                elif isinstance(entity, Player):
                    slug = self._slugs.get(target_pos)
                    if slug:
                        slug.apply_effects(weapon.get_effect())

    def end_turn(self) -> None:
        self._player.apply_poison()

        slugs_to_remove = []
        new_positions = {}

        for pos, slug in self._slugs.items():
            slug.apply_poison()
            if not slug.is_alive():
                slugs_to_remove.append(pos)
                self.get_tile(pos).set_weapon(slug.get_weapon())
            elif slug.can_move():
                valid_positions = self.get_valid_slug_positions(slug)
                new_pos = slug.choose_move(valid_positions, pos, self._player_position)
                if new_pos != pos:
                    new_positions[new_pos] = slug

        for pos in slugs_to_remove:
            del self._slugs[pos]

        for old_pos, slug in list(self._slugs.items()):
            if slug in new_positions.values():
                del self._slugs[old_pos]
        self._slugs.update(new_positions)

        for pos, slug in self._slugs.items():
            self.perform_attack(slug, pos)
            slug.end_turn()

    def handle_player_move(self, position_delta: Position) -> None:
        new_position = (self._player_position[0] + position_delta[0],
                        self._player_position[1] + position_delta[1])

        if not self.is_valid_position(new_position):
            return

        tile = self.get_tile(new_position)
        if tile.is_blocking():
            return

        self._player_position = new_position

        if tile.get_weapon() is not None:
            self._player.equip(tile.get_weapon())
            tile.remove_weapon()

        self.perform_attack(self._player, self._player_position)
        self.end_turn()

    def has_won(self) -> bool:
        for row in self._tiles:
            for tile in row:
                if (tile._symbol == 'G' and
                        self._player_position == (self._tiles.index(row),
                                                  row.index(tile))):
                    return len(self._slugs) == 0
        return False

    def has_lost(self) -> bool:
        return not self._player.is_alive()


def load_level(filename: str) -> SlugDungeonModel:
    tiles = []
    slugs = {}
    player = None
    player_position = None

    with open(filename, 'r') as file:
        lines = file.readlines()

    max_health = int(lines[0].strip())
    player = Player(max_health)

    map_lines = lines[1:]
    for x, line in enumerate(map_lines):
        row = []
        line = line.rstrip('\n')
        for y, char in enumerate(line):

            tile = create_tile(char)
            row.append(tile)

            if char == 'P':
                player_position = (x, y)
            elif char == 'N':
                slugs[(x, y)] = NiceSlug()
            elif char == 'A':
                slugs[(x, y)] = AngrySlug()
            elif char == 'L':
                slugs[(x, y)] = ScaredSlug()

        tiles.append(row)

    model = SlugDungeonModel(tiles, slugs, player, player_position)
    return model


def play_game(root: tk.Tk, file_path: str) -> None:
    controller = SlugDungeon(root, file_path)

    root.mainloop()


class DungeonMap(AbstractGrid):
    def __init__(
            self,
            master: Union[tk.Tk, tk.Frame],
            dimensions: tuple[int, int],
            size: tuple[int, int],
            **kwargs,
    ) -> None:
        super().__init__(master, dimensions, size)

    def redraw(self, tiles: list[list[Tile]], player_position: Position,
               slugs: dict[Position, Slug]) -> None:
        self.clear()
        rows, cols = len(tiles), len(tiles[0])
        self.set_dimensions((cols, rows))  # 交换维度

        for row in range(rows):
            for col in range(cols):
                tile = tiles[row][col]
                color = (FLOOR_COLOUR if tile._symbol == FLOOR_TILE else
                         WALL_COLOUR if tile._symbol == WALL_TILE else
                         GOAL_COLOUR)
                self.create_rectangle(*self.get_bbox((col, row)), fill=color, outline="black")

                # 在地图上渲染武器符号（位置已交换）
                if tile.get_weapon() is not None:
                    weapon_symbol = tile.get_weapon().get_symbol()
                    self.annotate_position((col, row), weapon_symbol)

        # 渲染玩家位置（位置已交换）
        self.create_oval(*self.get_bbox((player_position[1],
                                         player_position[0])),
                         fill=PLAYER_COLOUR, outline="black")
        self.annotate_position((player_position[1], player_position[0]), "P")

        # 渲染 slugs 及其符号（位置已交换）
        for position, slug in slugs.items():
            self.create_oval(*self.get_bbox((position[1], position[0])), fill=SLUG_COLOUR, outline="black")
            self.annotate_position((position[1], position[0]), slug.get_symbol())


class DungeonInfo(AbstractGrid):
    def __init__(self, master: Union[tk.Tk, tk.Frame], dimensions: tuple[int, int], size: tuple[int, int]) -> None:
        super().__init__(master, dimensions, size)

    def redraw(self, entities: dict[Position, Entity]) -> None:
        self.clear()

        # 设定行数为实体数量 + 1（额外一行用于显示标题），列数为5
        self.set_dimensions((len(entities) + 1, 5))

        if self._size == SLUG_INFO_SIZE:
            # 绘制标题行
            headers = ["Name", "Position", "Weapon", "Health", "Poison"]
            for col, header in enumerate(headers):
                # 确保在第0行正确绘制标题
                self.annotate_position((0, col), header)

        # 绘制每个实体的信息
        for row, (position, entity) in enumerate(entities.items(), start=1):
            self.annotate_position((row, 0), entity.get_name())
            self.annotate_position((row, 1), str(position))
            weapon = entity.get_weapon()
            weapon_name = weapon.get_name() if weapon else "None"
            self.annotate_position((row, 2), weapon_name)
            self.annotate_position((row, 3), str(entity.get_health()))
            self.annotate_position((row, 4), str(entity.get_poison()))


class ButtonPanel(tk.Frame):

    def __init__(self, root: tk.Tk, on_load: Callable, on_quit: Callable) -> None:
        super().__init__(root)
        self.root = root
        self.pack()

        # Load Game button
        load_button = tk.Button(self, text="Load Game", command=on_load)
        load_button.pack(side=tk.LEFT, padx=10, pady=10)

        def combined_on_quit():
            on_quit()
            self.root.destroy()

        # Quit button
        quit_button = tk.Button(self, text="Quit", command=combined_on_quit)
        quit_button.pack(side=tk.RIGHT, padx=10, pady=10)

    def on_quit(self):
        self.root.destroy()


class SlugDungeon():

    def __init__(self, root: tk.Tk, filename: str) -> None:
        self.root = root
        self.model = load_level(filename)
        root.title("Slug Dungeon")

        # Create view components
        self.dungeon_map = DungeonMap(root, (10, 10), DUNGEON_MAP_SIZE)
        self.dungeon_map.pack()

        self.slug_info = DungeonInfo(root, (7, 5), SLUG_INFO_SIZE)
        self.slug_info.pack()

        self.player_info = DungeonInfo(root, (1, 5), (PLAYER_INFO_SIZE))
        self.player_info.pack()

        self.button_panel = ButtonPanel(root, self.load_level, root.quit)
        self.button_panel.pack(fill=tk.X, pady=10)

        # Bind key events
        root.bind("<Key>", self.handle_key_press)

        # Initial draw
        self.redraw()

    def redraw(self) -> None:
        self.dungeon_map.redraw(self.model.get_tiles(), self.model.get_player_position(), self.model.get_slugs())
        self.slug_info.redraw(self.model.get_slugs())
        self.player_info.redraw({self.model.get_player_position(): self.model.get_player()})

    def handle_key_press(self, event: tk.Event) -> None:
        if event.keysym not in ['a', 's', 'w', 'd', 'space']:
            return

        direction_map = {
            'a': (0, -1),
            'd': (0, 1),
            'w': (-1, 0),
            's': (1, 0),
            'space': (0, 0)
        }

        move = direction_map.get(event.keysym)
        if move:
            self.model.handle_player_move(move)
            self.redraw()

            if self.model.has_won():
                if messagebox.askyesno(WIN_TITLE, WIN_MESSAGE):
                    self.load_level()
                else:
                    self.root.destroy()
            elif self.model.has_lost():
                if messagebox.askyesno(LOSE_TITLE, LOSE_MESSAGE):
                    self.load_level()
                else:
                    self.root.destroy()

    def load_level(self) -> None:
        filename = filedialog.askopenfilename()
        if filename:
            self.model = load_level(filename)
            self.redraw()


def main():
    root = tk.Tk()
    root.title("Slug Dungeon")
    app = SlugDungeon(root, "levels/level1.txt")

    root.mainloop()


if __name__ == "__main__":
    main()