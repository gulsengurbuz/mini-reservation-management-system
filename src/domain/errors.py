class ReservationError(Exception):
    pass
class DataRangeError(ReservationError):
    pass
class AvailabilityError(ReservationError):
    pass
class StateError(ReservationError):
    pass
class NotFoundError(ReservationError):
    pass
class InvalidMenuChoiceError(Exception):
    pass
class InvalidDateFormatError(Exception):
    pass
class DataTypeError(Exception):
    pass