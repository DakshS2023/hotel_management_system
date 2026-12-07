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
    text
)

from datetime import date


DATABASE_URL = "sqlite:///hotel_management.db"
engine = create_engine(DATABASE_URL)

meta = MetaData()


# =========================
# DATABASE TABLES
# =========================

"""
Room
- PRIMARY KEY: room_number (int)
- type (str)
- status (str OR bool)
- price_per_night (float)
"""

room = Table(
    "room", meta,
    Column("room_number", Integer, primary_key=True),
    Column("type", String),
    Column("status", Boolean),
    Column("price_per_night", Float)
)


"""
Guest
- PRIMARY KEY: email (str)
- name (str)
- contact (str)
- id_proof (bool)
"""

guest = Table(
    "guest", meta,
    Column("email", String, primary_key=True),
    Column("name", String),
    Column("contact", String),
    Column("id_proof", Boolean)
)


"""
Booking
- PRIMARY KEY: room_number (int)
- PRIMARY KEY: email (str)
- check_in (date)
- check_out (date)
- total_amount (float)
"""

booking = Table(
    "booking", meta,
    Column("room_number", Integer, primary_key=True),
    Column("email", String, primary_key=True),
    Column("check_in", Date),
    Column("check_out", Date),
    Column("total_amount", Float)
)

meta.create_all(engine)


# =========================
# GUEST TAB
# =========================

def add_guest(name, email, contact, id_proof):
    stmt = guest.insert().values(
        name=name,
        email=email,
        contact=contact,
        id_proof=id_proof
    )

    with engine.begin() as c:
        c.execute(stmt)

    print(f"{name} has been added as Guest.")


def search_guest(email):
    stmt = guest.select().where(guest.c.email == email)

    with engine.begin() as c:
        row = c.execute(stmt).fetchone()

    if row:
        print(row.name, row.contact, row.id_proof)
    else:
        print("Guest not found")

    return row


def show_all_guest():
    stmt = guest.select()

    with engine.begin() as conn:
        rows = conn.execute(stmt).fetchall()

    for i in rows:
        print(i.name, i.email, i.contact, i.id_proof)

    return rows


def update_guest_contact(email, new_contact):
    stmt = (
        guest.update()
        .where(guest.c.email == email)
        .values(contact=new_contact)
    )

    with engine.begin() as conn:
        conn.execute(stmt)
        print(f"Contact updated for {email}")


def delete_guest(email):
    stmt = (
        guest.delete()
        .where(guest.c.email == email)
    )

    with engine.begin() as conn:
        conn.execute(stmt)
        print(f"{email} deleted from system.")


# =========================
# ROOM TAB
# =========================

def add_room(room_number, type, status, price_per_night):
    stmt = room.insert().values(
        room_number=room_number,
        type=type,
        status=status,
        price_per_night=price_per_night
    )

    with engine.begin() as c:
        c.execute(stmt)

    print(f"{room_number} has been added to Hotel")


def search_room(room_number):
    stmt = room.select().where(
        room.c.room_number == room_number
    )

    with engine.begin() as conn:
        row = conn.execute(stmt).fetchone()

    if row:
        print(
            row.room_number,
            row.type,
            row.status,
            row.price_per_night
        )
    else:
        print("Room not found")

    return row


def show_all_room():
    stmt = room.select()

    with engine.begin() as conn:
        rows = conn.execute(stmt).fetchall()

    for i in rows:
        print(
            i.room_number,
            i.type,
            i.status,
            i.price_per_night
        )

    return rows


def update_room_status(room_number, new_status):
    stmt = (
        room.update()
        .where(room.c.room_number == room_number)
        .values(status=new_status)
    )

    with engine.begin() as conn:
        conn.execute(stmt)
        print(f"Status updated for Room {room_number}")


def delete_room(room_number):
    stmt = (
        room.delete()
        .where(room.c.room_number == room_number)
    )

    with engine.begin() as conn:
        conn.execute(stmt)
        print(f"Room {room_number} has been deleted from the Hotel")


# =========================
# BOOKING TAB
# =========================

def create_booking(email, room_number, check_in, check_out):
    guest_stmt = guest.select().where(
        guest.c.email == email
    )

    room_stmt = room.select().where(
        room.c.room_number == room_number
    )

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

        booking_stmt = booking.insert().values(
            room_number=room_number,
            email=email,
            check_in=check_in,
            check_out=check_out,
            total_amount=total_amount
        )

        conn.execute(booking_stmt)

        with engine.begin() as c:
            c.execute(booking_stmt)

        print(f"{name} has been added as Guest.")

        update_stmt = (
            room.update()
            .where(room.c.room_number == room_number)
            .values(status=False)
        )

        conn.execute(update_stmt)

        print("Booking created successfully.")
        print(f"Total Amount: ${total_amount}")


def cancel_booking(email, room_number):
    with engine.begin() as conn:
        result = conn.execute(
            booking.delete().where(
                (booking.c.email == email) &
                (booking.c.room_number == room_number)
            )
        )

        if result.rowcount == 0:
            print("Booking not found")
            return

        conn.execute(
            room.update()
            .where(room.c.room_number == room_number)
            .values(status=True)
        )

        print("Booking cancelled")


def check_in(email, room_number):
    with engine.begin() as conn:
        b = conn.execute(
            booking.select().where(
                (booking.c.email == email) &
                (booking.c.room_number == room_number)
            )
        ).fetchone()

        if not b:
            print("Booking not found")
            return

        print("Guest checked in")


def check_out(email, room_number):
    with engine.begin() as conn:
        b = conn.execute(
            booking.select().where(
                (booking.c.email == email) &
                (booking.c.room_number == room_number)
            )
        ).fetchone()

        if not b:
            print("Booking not found")
            return

        conn.execute(
            room.update()
            .where(room.c.room_number == room_number)
            .values(status=True)
        )

        print("Guest checked out")


# =========================
# LOGIN SYSTEM
# =========================

def login():
    print("=== LOGIN ===")

    user = input("Username: ")
    pw = input("Password: ")

    if user == "admin" and pw == "1234":
        main_menu()
    else:
        print("Wrong login")
        login()


def check_out(email, room_number):
    with engine.begin() as conn:
        b = conn.execute(
            booking.select().where(
                (booking.c.email == email) &
                (booking.c.room_number == room_number)
            )
        ).fetchone()

        if not b:
            print("Booking not found")
            return

        conn.execute(
            room.update()
            .where(room.c.room_number == room_number)
            .values(status=True)
        )

        print("Guest checked out")


# =========================
# MAIN MENU
# =========================

def main_menu():
    while True:
        print("\nMAIN MENU")
        print("1. Guest")
        print("2. Room")
        print("3. Booking")
        print("4. Exit")

        c = input("Choice: ")

        if c == "1":
            guest_menu()

        elif c == "2":
            room_menu()

        elif c == "3":
            booking_menu()

        elif c == "4":
            break


# =========================
# GUEST MENU
# =========================

def guest_menu():
    while True:
        print("\nGUEST MENU")
        print("1. Add Guest")
        print("2. Search Guest")
        print("3. Show All")
        print("4. Update Contact")
        print("5. Delete")
        print("6. Back")

        c = input("Choice: ")

        if c == "1":
            add_guest(
                input("Name: "),
                input("Email: "),
                input("Contact: "),
                bool(int(input("ID proof (1/0): ")))
            )

        elif c == "2":
            search_guest(input("Email: "))

        elif c == "3":
            show_all_guest()

        elif c == "4":
            update_guest_contact(
                input("Email: "),
                input("New contact: ")
            )

        elif c == "5":
            delete_guest(input("Email: "))

        elif c == "6":
            break


# =========================
# ROOM MENU
# =========================

def room_menu():
    while True:
        print("\nROOM MENU")
        print("1. Add Room")
        print("2. Show All")
        print("3. Update Status")
        print("4. Delete")
        print("5. Back")

        c = input("Choice: ")

        if c == "1":
            add_room(
                int(input("Room number: ")),
                input("Type: "),
                float(input("Price: "))
            )

        elif c == "2":
            show_all_room()

        elif c == "3":
            update_room_status(
                int(input("Room number: ")),
                bool(int(input("Status 1/0: ")))
            )

        elif c == "4":
            delete_room(int(input("Room number: ")))

        elif c == "5":
            break


# =========================
# BOOKING MENU
# =========================

def booking_menu():
    while True:
        print("\nBOOKING MENU")
        print("1. Create Booking")
        print("2. Check In")
        print("3. Check Out")
        print("4. Cancel Booking")
        print("5. Back")

        c = input("Choice: ")

        if c == "1":
            create_booking(
                input("Email: "),
                int(input("Room number: ")),
                datetime.strptime(
                    input("Check-in YYYY-MM-DD: "),
                    "%Y-%m-%d"
                ).date(),
                datetime.strptime(
                    input("Check-out YYYY-MM-DD: "),
                    "%Y-%m-%d"
                ).date()
            )

        elif c == "2":
            check_in(
                input("Email: "),
                int(input("Room number: "))
            )

        elif c == "3":
            check_out(
                input("Email: "),
                int(input("Room number: "))
            )

        elif c == "4":
            cancel_booking(
                input("Email: "),
                int(input("Room number: "))
            )

        elif c == "5":
            break


# =========================
# START PROGRAM
# =========================

login()