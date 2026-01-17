# rezercasyon sistemleri içerisinde geçen kavramları tek bir noktada tanımlıyoruz.
from datetime import date
from dataclasses import dataclass
from enum import Enum
class ReservationStatus(str, Enum):
    ACTIVE = "ACTIVE"
    CANCELLED = "CANCELLED"
@dataclass
class Customer:
    customer_id : int
    full_name : str

@dataclass
class Reservation:
    reservation_id: int = 0
    customer: Customer = None
    start_date: date = None
    end_date: date = None
    status: ReservationStatus = ReservationStatus.ACTIVE
    def overlaps(self,start_date : date, end_date : date) -> bool:
        return self.start_date < end_date and start_date < self.end_date

    @property
    def isActive(self) -> bool:
        return Reservation.status == ReservationStatus.ACTIVE
