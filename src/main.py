
from src.services import ParcelService


def display_menu():
    print("\n================================")
    print(" PARCEL DISPATCH AND DELIVERY TRACKER")
    print("================================")
    print("1. Register Parcel")
    print("2. Search Parcel")
    print("3. View All Parcels")
    print("4. Update Parcel Status")
    print("5. Exit")
    print("================================")


def main():
    service = ParcelService()

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                parcel_id = input("Enter Parcel ID: ").strip()
                sender = input("Enter Sender Name: ").strip()
                receiver = input("Enter Receiver Name: ").strip()

                print(service.register_parcel(
                    parcel_id, sender, receiver
                ))

            elif choice == "2":
                parcel_id = input("Enter Parcel ID: ").strip()
                parcel = service.get_parcel(parcel_id)

                if parcel:
                    print("\nParcel Details:")
                    print("Parcel ID:", parcel[0])
                    print("Sender:", parcel[1])
                    print("Receiver:", parcel[2])
                    print("Status:", parcel[3])
                else:
                    print("Parcel not found.")

            elif choice == "3":
                parcels = service.get_all_parcels()

                if not parcels:
                    print("No parcels registered.")
                else:
                    print("\nAll Parcels:")
                    for parcel in parcels:
                        print(parcel)

            elif choice == "4":
                parcel_id = input("Enter Parcel ID: ").strip()
                print("Available statuses: QUEUED, DISPATCHED, DELIVERED")
                new_status = input("Enter new status: ").strip().upper()

                print(service.update_parcel_status(
                    parcel_id, new_status
                ))

            elif choice == "5":
                print("Thank you for using the tracker!")
                break

            else:
                print("Invalid choice. Please try again.")

        except (ValueError, Exception) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
