from settings import*
from level_data import LevelData
from map_renderer import MapRenderer

class Engine:
    def __init__(self, app):
        self.app = app
        #
        self.level_data = LevelData(self)
        self.map_renderer = MapRenderer(self)

    def update(self):
        pass

    def draw2d(self):
        self.map_renderer.draw()

    def draw3d(self):
        pass

    def draw(self):
        ray.begin_drawing()
        ray.clear_background(ray.BLACK)
        #
        self.draw3d()
        self.draw2d()
        #
        ray.end_drawing()