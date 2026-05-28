import sqlite3

def buy_bernabeu_tickets(user_id, match_id, requested_quantity):
    conn = sqlite3.connect('madrid_db.sqlite')
    cursor = conn.cursor()

    # Flaw 1: Raw SQL string interpolation (SQL Injection risk)
    cursor.execute(f"SELECT available_seats FROM matches WHERE id = {match_id}")
    row = cursor.fetchone()
    
    if not row:
        return "Match not found"
        
    available_seats = row[0]

    # Flaw 2: Missing check for negative requested_quantity
    # A user could pass -100 and magically add seats to the stadium while getting a refund
    if available_seats >= requested_quantity:
        new_seat_count = available_seats - requested_quantity
        
        # Flaw 3: Race condition. No database lock. 
        # Two users buying the last ticket at the exact same millisecond will both succeed.
        cursor.execute(f"UPDATE matches SET available_seats = {new_seat_count} WHERE id = {match_id}")
        conn.commit()
        
        return "Hala Madrid! VIP Tickets secured."
    else:
        return "Match is completely sold out!"