from anbor_types import ID_T, Command
from anbor_types.gallery.image.dto import ImageCreateDTO, ImageMoveDTO, ImageUpdateDTO


class ImageCreateCommand(ImageCreateDTO, Command): ...


class ImageUpdateCommand(ImageUpdateDTO, Command):
    id: ID_T


class ImageMoveCommand(ImageMoveDTO, Command): ...


class ImageDeleteCommand(Command):
    id: ID_T
