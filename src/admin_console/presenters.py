from typing import List
from src.domain.models import Reservation, ReservationStatus


def show_message(msg: str) -> None:
    print(msg)


def show_error(msg: str) -> None:
    print(f"[ERROR] {msg}")


def format_reservation(r: Reservation) -> str:
    status = r.status.value if hasattr(r.status, "value") else str(r.status)
    return (
        f"Reservation #{r.reservation_id} | "
        f"Customer: {r.customer.customer_id} - {r.customer.full_name} | "
        f"Dates: {r.start_date} -> {r.end_date} | "
        f"Status: {status}"
    )


def show_reservation(r: Reservation) -> None:
    print(format_reservation(r))


def show_reservations(items: List[Reservation]) -> None:
    if not items:
        print("No reservations found.")
        return

    print("\n--- Reservations ---")
    for r in items:
        print(format_reservation(r))
