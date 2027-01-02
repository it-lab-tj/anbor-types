import time
from enum import IntEnum, StrEnum
from typing import Annotated, Literal, Optional, TypeAlias

import msgspec

from anbor_types.notification.inbox import Inbox

RPCDirection = Literal["c", "s", "b"]


def _time() -> int:
    return int(time.time())


class RPCKindEnum(StrEnum):
    PING = "con.ping"
    PONG = "con.pong"
    ABORT = "con.abort"
    INBOX = "notify.inbox"


# Who may send it: server, client or both.
RPC__DIRECTION_MAP: dict[RPCKindEnum, RPCDirection] = {
    RPCKindEnum.PING: "s",
    RPCKindEnum.PONG: "c",
    RPCKindEnum.ABORT: "b",
    RPCKindEnum.INBOX: "s",
}


class RPCAbortCodes(IntEnum):
    """
    Abort reasons.

    100 - Invalid RPC (frame, validation error, ...),
    101 - Invalid RPC direction,
    102 - Keepalive timeout (PONG not received in required interval),
    103 - Unexpected PONG,

    200 - Disconnected

    500 - Internal error,
    """

    # Client Error
    INVALID_RPC = 100
    INVALID_RPC_DIRECTION = 101
    KEEPALIVE_TIMEOUT = 102
    UNEXPECTED_PONG = 103

    # Connection specific
    DISCONNECTED = 200

    # Server specific
    INTERNAL_ERROR = 500

    def __str__(self) -> str:
        return f"{self.name} ({self.value})"


# HARDCODED: no shared limit for free-form diagnostics yet.
RPC_DETAIL_MAX_LENGTH = 1024

MATTimestamp = Annotated[
    int, msgspec.Meta(ge=0, description="Sender time in UNIX epoch seconds")
]
MATAbortCode = Annotated[
    RPCAbortCodes,
    msgspec.Meta(
        extra_json_schema={"x-enum-varnames": [m.name for m in RPCAbortCodes]}
    ),
]
MATRPCDetail = Annotated[str, msgspec.Meta(max_length=RPC_DETAIL_MAX_LENGTH)]


class BaseRPCModel(msgspec.Struct, tag_field="kind", kw_only=True): ...


class PingRPC(BaseRPCModel, tag=RPCKindEnum.PING.value):
    ts: MATTimestamp = msgspec.field(default_factory=_time)


class PongRPC(BaseRPCModel, tag=RPCKindEnum.PONG.value):
    ts: MATTimestamp = msgspec.field(default_factory=_time)


class InboxRPC(BaseRPCModel, tag=RPCKindEnum.INBOX.value):
    payload: Inbox


class AbortRPC(BaseRPCModel, tag=RPCKindEnum.ABORT.value):
    code: MATAbortCode
    # Defaults to the code's name.
    detail: Optional[MATRPCDetail] = None
    exc_info: Optional[MATRPCDetail] = None

    def __post_init__(self) -> None:
        if self.detail is None:
            self.detail = self.code.name


# ``TypeAlias``, not ``type``: msgspec must see through it.
RPC: TypeAlias = PingRPC | PongRPC | AbortRPC | InboxRPC


def kind_of(rpc: RPC) -> RPCKindEnum:
    return RPCKindEnum(type(rpc).__struct_config__.tag)
