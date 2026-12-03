from anbor_types import Command
from anbor_types.notification.dto import NotificationIdsDTO


class NotificationMarkReadCommand(NotificationIdsDTO, Command): ...


class NotificationDeleteCommand(NotificationIdsDTO, Command): ...


class NotificationDeleteAllCommand(Command): ...
