from src.repository.reservation_repo import ReservationRepository
from src.service.reservation_service import ReservationService
from src.admin_console.handlers import AdminConsole

def main() -> None:

    repo = ReservationRepository()

    service = ReservationService(repo)

    console = AdminConsole(service)

    console.run()


if __name__ == "__main__":
    main()
