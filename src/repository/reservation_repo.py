from typing import List, Optional
from src.domain.models import Reservation
from src.domain.errors import NotFoundError

class ReservationRepository:
   def __init__(self)->None:
     self._reservations: List[Reservation] = []
     self._next_id: int = 1

   #id oluşturma
   def _generate_id(self) -> None:
       rid = self._next_id
       self._next_id += 1
       return rid

   def add(self,reservation: Reservation) -> Reservation:
       reservation.reservation_id = self._generate_id()
       self._reservations.append(reservation)
       return reservation

   def get_by_id(self,reservation_id: int) -> Reservation:
       for r in self._reservations:
           if r.reservation_id == reservation_id:
               return r
       raise NotFoundError(f"Reservation not found: id={reservation_id}")

   def list_all(self) -> List[Reservation]:
       return list(self._reservations)

   def list_by_customer(self,customer_id: int) -> List[Reservation]:
       result: List[Reservation] = []

       for reservation in self._reservations:
           if reservation.customer.customer_id == customer_id:
               result.append(reservation)

       return result

   def update (self,reservation: Reservation) -> Reservation:
       for i, r in enumerate(self._reservations):
           if r.reservation_id == reservation.reservation_id:
               self._reservations[i] = reservation
               return
       raise NotFoundError(f"Reservation not found for update: id={reservation.reservation_id}")




