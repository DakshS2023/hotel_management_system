# Initialization of C0DE
import sqlalchemy
from sqlalchemy import (
    MetaData,
    Table,
    Column,
    create_engine,
    Integer,
    String,
    Float,
    Boolean,
    Date,
    text,
)

from datetime import date, time, datetime
import os
import questionary

DATABASE_URL = "sqlite:///hotel_management.db"
engine = create_engine(DATABASE_URL)

meta = MetaData()

"""
Room
- PRIMARY KEY: room_number (int)
- type (str)
- status (str OR bool)
- price_per_night (float)
"""
room = Table(
    "room",
    meta,
    Column("room_number", Integer, primary_key=True),
    Column("type", String),
    Column("status", Boolean),
    Column("price_per_night", Float),
)
"""
Guest
- PRIMARY KEY: email (str)
- name (str)
- contact (str)
- id_proof (str)
"""
guest = Table(
    "guest",
    meta,
    Column("email", String, primary_key=True),
    Column("name", String),
    Column("contact", String),
    Column("id_proof", String),
)
"""
Booking
- PRIMARY KEY: room_number (int)
- PRIMARY KEY: email (str)
- check_in (date)
- check_out (date)
- total amount (float)
"""
booking = Table(
    "booking",
    meta,
    Column("room_number", Integer, primary_key=True),
    Column("email", String, primary_key=True),
    Column("check_in", Date),
    Column("check_out", Date),
    Column("total_amount", Float),
)
meta.create_all(engine)


# Guest Tab
def add_guest(name, email, contact, id_proof):
    idproofconvert = "True" if id_proof else "False"
    stmt = guest.insert().values(
        name=name, email=email, contact=contact, id_proof=idproofconvert
    )
    with engine.begin() as c:
        c.execute(stmt)
    print(f"{name} has been added as Guest.")


def search_guest(email):
    stmt = guest.select().where(guest.c.email == email)
    with engine.begin() as c:
        row = c.execute(stmt).fetchone()
    if row:
        print(f""" 
        Name: {row.name}
        Contact No: {row.contact}
        ID Proof: {row.id_proof}
        """)
    else:
        print("Guest not found")
    return row


# SHOW_ALL_GUEST MOVED DOWN


def update_guest_contact(email, new_contact):
    stmt = guest.update().where(guest.c.email == email).values(contact=new_contact)
    with engine.begin() as conn:
        conn.execute(stmt)
        print(f"Contact updated for {email}")


def delete_guest(email):
    stmt = guest.delete().where(guest.c.email == email)
    with engine.begin() as conn:
        conn.execute(stmt)
        print(f"{email} deleted from system.")


def get_all_guest():
    with engine.begin() as c:
        stmt = sqlalchemy.select(guest.c.email)
        emails = c.execute(stmt).scalars().all()
    return emails


# Room Tab
def add_room(room_number, type, status, price_per_night):
    stmt = room.insert().values(
        room_number=room_number,
        type=type,
        status=status,
        price_per_night=price_per_night,
    )
    with engine.begin() as c:
        c.execute(stmt)
    print(f"{room_number} has been added to Hotel")


def search_room(room_number):
    stmt = room.select().where(room.c.room_number == room_number)
    with engine.begin() as conn:
        row = conn.execute(stmt).fetchone()
    if row:
        print(f""" 
        Room number: {row.room_number}
        Type: {row.type}
        Status: {row.status}
        Price (per night): ${row.price_per_night} SGD
        """)
    else:
        print("Room not found")
    return row


# SHOW_ALL_ROOM MOVED DOWN


def update_room_status(room_number, new_status):
    stmt = (
        room.update().where(room.c.room_number == room_number).values(status=new_status)
    )
    with engine.begin() as conn:
        conn.execute(stmt)
        print(f"Status updated for Room {room_number}")


def delete_room(room_number):
    stmt = room.delete().where(room.c.room_number == room_number)
    with engine.begin() as conn:
        conn.execute(stmt)
        print(f"Room {room_number} has been deleted from the Hotel")


# Booking Tab
def create_booking(email, room_number, check_in, check_out):
    guest_stmt = guest.select().where(guest.c.email == email)
    room_stmt = room.select().where(room.c.room_number == room_number)

    with engine.begin() as conn:
        guest_row = conn.execute(guest_stmt).fetchone()
        room_row = conn.execute(room_stmt).fetchone()
    with engine.begin() as conn:
        guest_row = conn.execute(guest_stmt).fetchone()
        room_row = conn.execute(room_stmt).fetchone()

        if not guest_row:
            print("Guest does not exist.")
            return
        if not room_row:
            print("Room does not exist.")
            return
        if room_row.status == False:
            print("Room is not available.")
            return

        total_days = (check_out - check_in).days
        if total_days <= 0:
            print("Invalid booking dates.")
            return

        total_amount = total_days * room_row.price_per_night
        total_amount = total_days * room_row.price_per_night

        booking_stmt = booking.insert().values(
            room_number=room_number,
            email=email,
            check_in=check_in,
            check_out=check_out,
            total_amount=total_amount,
        )

        conn.execute(booking_stmt)

        update_stmt = (
            room.update().where(room.c.room_number == room_number).values(status=False)
        )

        conn.execute(update_stmt)

        print("Booking created successfully.")
        print(f"Total Amount: ${total_amount}")
        print("Booking created successfully.")
        print(f"Total Amount: ${total_amount}")


def cancel_booking(email, room_number):
    with engine.begin() as conn:
        result = conn.execute(
            booking.delete().where(
                (booking.c.email == email) & (booking.c.room_number == room_number)
            )
        )

        if result.rowcount == 0:
            print("Booking not found")
            return
        if result.rowcount == 0:
            print("Booking not found")
            return

        conn.execute(
            room.update().where(room.c.room_number == room_number).values(status=True)
        )

        print("Booking cancelled")
        print("Booking cancelled")


def check_in(email, room_number):
    with engine.begin() as conn:
        b = conn.execute(
            booking.select().where(
                (booking.c.email == email) & (booking.c.room_number == room_number)
            )
        ).fetchone()

        if not b:
            print("Booking not found")
            return
        if not b:
            print("Booking not found")
            return

        print("Guest checked in")
        print("Guest checked in")


def check_out(email, room_number):
    with engine.begin() as conn:
        b = conn.execute(
            booking.select().where(
                (booking.c.email == email) & (booking.c.room_number == room_number)
            )
        ).fetchone()

        if not b:
            print("Booking not found")
            return
        if not b:
            print("Booking not found")
            return

        conn.execute(
            room.update().where(room.c.room_number == room_number).values(status=True)
        )

        print("Guest checked out")
        print("Guest checked out")


# LOGIN SYSTEM


def login():
    print("=== LOGIN ===")
    user = questionary.text("Username: ").ask()
    pw = questionary.password("Password: ").ask()

    if user == "manager" and pw == "1":
        main_menu()
    elif user == "receptionist" and pw == "1234":
        booking_menu()
    else:
        print("""
        Wrong login""")

        login()


def logout():
    print(f"User successfully logged-out")
    os.system("cls" if os.name == "nt" else "clear")
    login()


# MENUS
def main_menu():
    while True:
        c = questionary.select(
            "MAIN MENU CHOICES:", choices=["Guest", "Room", "Booking", "EXIT"]
        ).ask()

        if c == "Guest":
            guest_menu()
        elif c == "Room":
            room_menu()
        elif c == "Booking":
            booking_menu()
        elif c == "EXIT":
            logout()
        else:
            print("YouPutItWrongError: Invalid command")


# =========================
# GUEST MENU
# =========================

def guest_menu():
    while True:
        c = questionary.select(
            "GUEST MENU CHOICES:",
            choices=[
                "Add Guest",
                "Search Guest",
                "Show Guests Table",
                "Update Contact",
                "Delete Guest",
                "Back",
            ],
        ).ask()
        emails123 = get_all_guest()
        if c == "Add Guest":
            add_guest(
                input("Name: "),
                input("Email: "),
                input("Contact: "),
                questionary.confirm("ID Proof?: ").ask(),
            )

        elif c == "Search Guest":
            search_guest(
                questionary.autocomplete("Enter email: ", choices=emails123).ask()
            )

        elif c == "Show Guests Table":
            show_all_guest()

        elif c == "Update Contact":
            update_guest_contact(
                questionary.autocomplete("Enter email: ", choices=emails123).ask(),
                questionary.text("New contact: ").ask(),
            )

        elif c == "Delete Guest":
            delete_guest(
                questionary.autocomplete("Enter email: ", choices=emails123).ask()
            )

        elif c == "Back":
            break
        else:
            print("YouPutItWrongError: Invalid command")


# =========================
# ROOM MENU
# =========================

def room_menu():
    while True:
        c = questionary.select(
            "ROOM MENU CHOICES:",
            choices=[
                "Add Room",
                "Show Rooms Table",
                "Update Status",
                "Delete",
                "Back",
            ],
        ).ask()

        if c == "Add Room":
            add_room(
                int(input("Room number: ")),
                input("Type: "),
                True,
                float(input("Price: ")),
            )

        elif c == "Show Rooms Table":
            show_all_room()

        elif c == "Update Status":
            update_room_status(
                int(input("Room number: ")), bool(int(input("Status 1/0: ")))
            )

        elif c == "Delete":
            delete_room(int(input("Room number: ")))

        elif c == "Back":
            break
        else:
            print("YouPutItWrongError: Invalid command")


# =========================
# BOOKING MENU
# =========================

def booking_menu():
    while True:
        c = questionary.select(
            "BOOKING MENU CHOICES:",
            choices=[
                "Create Booking",
                "Show Rooms Table",
                "Update Status",
                "Delete",
                "Back",
            ],
        ).ask()

        if c == "Create Booking":
            create_booking(
                input("Email: "),
                int(input("Room number: ")),
                datetime.strptime(input("Check-in YYYY-MM-DD: "), "%Y-%m-%d").date(),
                datetime.strptime(input("Check-out YYYY-MM-DD: "), "%Y-%m-%d").date(),
            )

        elif c == "Check In":
            check_in(input("Email: "), int(input("Room number: ")))

        elif c == "Check Out":
            check_out(input("Email: "), int(input("Room number: ")))

        elif c == "Cancel Booking":
            cancel_booking(input("Email: "), int(input("Room number: ")))

        elif c == "Back":
            break
        else:
            print("YouPutItWrongError: Invalid command")


from rich.console import Console
from rich.table import Table


def show_all_guest():
    table = Table(title="Guest List")

    table.add_column("Name", style="cyan", no_wrap=True)
    table.add_column("Email", style="magenta")
    table.add_column("Contact", style="green", no_wrap=True)
    table.add_column("ID Proof", style="red3")

    stmt = guest.select()
    with engine.begin() as conn:
        rows = conn.execute(stmt).fetchall()
    for i in rows:
        table.add_row(str(i.name), str(i.email), str(i.contact), str(i.id_proof))
    console = Console()
    console.print(table)


def show_all_room():
    table = Table(title="Room List")

    table.add_column("Room Number", style="cyan")
    table.add_column("Type", style="magenta")
    table.add_column("Status", style="green", no_wrap=True)
    table.add_column("Price Per Night ($)", style="red3")

    stmt = room.select()
    with engine.begin() as conn:
        rows = conn.execute(stmt).fetchall()
    for i in rows:
        table.add_row(
            str(i.room_number), str(i.type), str(i.status), str(i.price_per_night)
        )
    console = Console()
    console.print(table)


def show_all_booking():
    table = Table(title="Booking List")

    table.add_column("Email", style="cyan")
    table.add_column("Room Number", style="magenta")
    table.add_column("Check In Date", style="green")
    table.add_column("Check Out Date", style="red3")

    stmt = booking.select()
    with engine.begin() as conn:
        rows = conn.execute(stmt).fetchall()
    for i in rows:
        table.add_row(
            str(i.email), str(i.room_number), str(i.check_in), str(i.check_out)
        )
    console = Console()
    console.print(table)

# =========================
# START PROGRAM
# =========================

login()
