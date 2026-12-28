import msgspec


class WebSocketTicketDTO(msgspec.Struct):
    ticket: str
