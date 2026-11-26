class Resident:
    def __init__(self, name, flat_no, maintenance_fee, status):
        self.name = name
        self.flat_no = flat_no
        self.maintenance_fee = maintenance_fee
        self.status = status if status in ("Paid", "Pending") else "Pending"

    def display_details(self):
        print(f"Name: {self.name} | Flat No: {self.flat_no} | "
              f"Fee: ₹{self.maintenance_fee} | Status: {self.status}")


class Society:
    def __init__(self, society_name):
        self.society_name = society_name
        self.residents = []

    def add_resident(self, resident):
        self.residents.append(resident)

    def display_all_maintenance(self):
        print(f"\n--- {self.society_name} Maintenance Records ---")
        for resident in self.residents:
            resident.display_details()


# Example usage
society = Society("Green Valley Apartments")

r1 = Resident("Aarav Sharma", "A-101", 2500, "Paid")
r2 = Resident("Priya Patel", "B-204", 2500, "Pending")
r3 = Resident("Rohan Kulkarni", "C-302", 3000, "Paid")

society.add_resident(r1)
society.add_resident(r2)
society.add_resident(r3)

society.display_all_maintenance()
