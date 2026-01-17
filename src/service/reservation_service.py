
from src.repository.reservation_repo import ReservationRepository
from src.domain.models import *
from datetime import date
from typing import List
from src.domain.errors import *
class ReservationService:
    def __init__(self,repo: ReservationRepository):
        self._repo = repo

    def create_reservation(self,customer_id: int,full_name:str,start_date:date,end_date:date) -> Reservation:
        if start_date >= end_date:
            raise DataRangeError("Start date must be earlier than end date.")
        for rezervation in self._repo.list_all():
            if rezervation.status != ReservationStatus.ACTIVE:
                continue
            if rezervation.overlaps(start_date, end_date):
                raise AvailabilityError("Selected dates are not available.")

        customer =  Customer(customer_id=customer_id, full_name = full_name)
        reservation = Reservation(customer=customer, start_date=start_date, end_date=end_date)
        return self._repo.add(reservation)


    def cancel_reservation(self, reservation_id: int) -> Reservation:
        reservation = self._repo.get_by_id(reservation_id)  # bulamazsa NotFoundError gelir

        if reservation.status == ReservationStatus.CANCELLED:
            raise StateError("Reservation is already cancelled.")

        reservation.status = ReservationStatus.CANCELLED
        self._repo.update(reservation)
        return reservation


    def list_all(self) -> List[Reservation]:
        return self._repo.list_all()


    def list_by_customer(self, customer_id: int) -> List[Reservation]:
        return self._repo.list_by_customer(customer_id)


    def check_availability(self, start_date: date, end_date: date) -> bool:
        if start_date >= end_date:
            raise DataRangeError("Start date must be earlier than end date.")

        for existing in self._repo.list_all():
            if existing.status != ReservationStatus.ACTIVE:
                continue
            if existing.overlaps(start_date, end_date):
                return False

        return True


    def get_reservation(self, reservation_id: int) -> Reservation:
        return self._repo.get_by_id(reservation_id)
