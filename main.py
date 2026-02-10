class Train:
    Price = {
        "General" : 600,
        "Sleeper" : 800,
        "3E" : 1100,
        "3A" : 1400,
        "2A" : 1900,
        "1A" : 2500
    }

    def __init__(self, seat_type, from_place, to_place):
        self.seat_type = seat_type
        self.from_place = from_place
        self.to_place = to_place

    def chose(self):
        print(f"Ticket is available in {self.Price[self.seat_type]} from {self.from_place} to {self.to_place}")
        print(f"press 1 to book ticket or any other number to cancel")

    def book(self):
        decision = int(input("Enter the your choice!")) 
        print(f"you chose {decision}")
        if decision == 1:
            print(f"your ticket is booked from {self.from_place} to {self.to_place}")
            print(f"your price is {self.Price[self.seat_type]} rupees")

        else:
            print("your ticket is cancelled")

seat_type = input("Enter the type of your seat: ")
from_place = input("Enter the place you want to go from: ")
to_place = input("Enter the place you want to go to: ")



train_ticket = Train(seat_type, from_place, to_place)
train_ticket.chose()


train_ticket.book()
    