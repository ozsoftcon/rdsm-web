
from os.path import dirname, abspath, join
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from .router import (
    IndexPageRouter,
    AboutPageRouter,
    ProductionRouter,
    LightHouseRouter,
    ContactRouter
)

THIS_FILE_PATH = abspath(__file__)
PARENT_FOLDER = dirname(THIS_FILE_PATH)
IMAGES_FOLDER = join(PARENT_FOLDER, "assets/images")

class RDSMApp(FastAPI):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.mount("/assets/images", StaticFiles(directory=IMAGES_FOLDER), name="images")

        self.include_router(IndexPageRouter())
        self.include_router(AboutPageRouter())
        self.include_router(ProductionRouter())
        self.include_router(LightHouseRouter())
        self.include_router(ContactRouter())
