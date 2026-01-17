from datetime import date
from typing import Optional

from src.domain.errors import (
    DataRangeError,
    AvailabilityError,
    StateError,
    NotFoundError,
    InvalidMenuChoiceError,
    InvalidDateFormatError,
    DataTypeError,
)
from src.service.reservation_service import ReservationService

from src.admin_console.menu import get_menu_text
from src.admin_console import presenters


class AdminConsole:
    def __init__(self, service: ReservationService) -> None:
        self._service = service

    def run(self) -> None:
        while True:
            try:
                choice = self._read_menu_choice()
                if choice == 1:
                    self._create_flow()
                elif choice == 2:
                    self._cancel_flow()
                elif choice == 3:
                    self._list_all_flow()
                elif choice == 4:
                    self._customer_reservations_flow()
                elif choice == 5:
                    self._availability_flow()
                elif choice == 6:
                    presenters.show_message("Goodbye.")
                    break
                else:

                    raise InvalidMenuChoiceError("Invalid menu option.")
            except (InvalidMenuChoiceError, InvalidDateFormatError, DataTypeError) as e:
                presenters.show_error(str(e))
            except (DataRangeError, AvailabilityError, StateError, NotFoundError) as e:
                presenters.show_error(str(e))
            except KeyboardInterrupt:
                presenters.show_message("\nInterrupted. Exiting.")
                break



    def _read_menu_choice(self) -> int:
        raw = input(get_menu_text()).strip()
        if not raw:
            raise InvalidMenuChoiceError("Menu choice cannot be empty.")
        if not raw.isdigit():
            raise InvalidMenuChoiceError("Menu choice must be a number.")
        return int(raw)

    def _read_int(self, prompt: str) -> int:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            raise DataTypeError("Please enter a valid integer value.")

    def _read_non_empty(self, prompt: str) -> str:
        raw = input(prompt).strip()
        if not raw:
            raise DataTypeError("This field cannot be empty.")
        return raw

    def _read_date(self, prompt: str) -> date:
        raw = input(prompt).strip()

        try:
            y_str, m_str, d_str = raw.split("-")
            y, m, d = int(y_str), int(m_str), int(d_str)
            return date(y, m, d)
        except Exception:
            raise InvalidDateFormatError("Invalid date format. Use YYYY-MM-DD.")



    def _create_flow(self) -> None:
        presenters.show_message("\n[Create Reservation]")
        customer_id = self._read_int("Customer ID: ")
        full_name = self._read_non_empty("Customer Full Name: ")
        start_date = self._read_date("Start date (YYYY-MM-DD): ")
        end_date = self._read_date("End date (YYYY-MM-DD): ")

        created = self._service.create_reservation(
            customer_id=customer_id,
            full_name=full_name,
            start_date=start_date,
            end_date=end_date,
        )
        presenters.show_message("Reservation created successfully:")
        presenters.show_reservation(created)

    def _cancel_flow(self) -> None:
        presenters.show_message("\n[Cancel Reservation]")
        reservation_id = self._read_int("Reservation ID to cancel: ")

        cancelled = self._service.cancel_reservation(reservation_id)
        presenters.show_message("Reservation cancelled:")
        presenters.show_reservation(cancelled)

    def _list_all_flow(self) -> None:
        presenters.show_message("\n[List All Reservations]")
        items = self._service.list_all()
        presenters.show_reservations(items)

    def _customer_reservations_flow(self) -> None:
        presenters.show_message("\n[Customer Reservations]")
        customer_id = self._read_int("Customer ID: ")
        items = self._service.list_by_customer(customer_id)
        presenters.show_reservations(items)

    def _availability_flow(self) -> None:
        presenters.show_message("\n[Check Availability]")
        start_date = self._read_date("Start date (YYYY-MM-DD): ")
        end_date = self._read_date("End date (YYYY-MM-DD): ")

        available = self._service.check_availability(start_date, end_date)
        if available:
            presenters.show_message("Available: YES")
        else:
            presenters.show_message("Available: NO")
