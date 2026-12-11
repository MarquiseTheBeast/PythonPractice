import sqlite3  # Import SQLite model

DAT_FILE = 'person.dat'
DATABASE_FILE = 'contacts.db'

def main():
    # SQL connection to the database file. Will create new file if it doesn't exist in same folder.
    conn = sqlite3.connect('contacts.db')
    
    # Get cursor for the database.
    cursor = conn.cursor()

    # Create table
    person_table = '''CREATE TABLE IF NOT EXISTS Person (PersonID INTEGER PRIMARY KEY NOT NULL, PersonName TEXT NOT NULL, PersonPhoneNumber TEXT NOT NULL)'''
    cursor.execute(person_table)

    special_people_table = '''CREATE TABLE IF NOT EXISTS NewerPerson (PersonID INTEGER PRIMARY KEY NOT NULL, PersonName TEXT NOT NULL, PersonPhoneNumber TEXT NOT NULL)'''
    cursor.execute(person_table)
    cursor.execute(special_people_table)

    conn.commit()

    # Insert values into table
    try:
        cursor.execute('''INSERT INTO Person (PersonID, PersonName, PersonPhoneNumber) VALUES (?, ?, ?)''', (1, "Marquise", "111-222-3333"))
        cursor.execute('''INSERT INTO Person (PersonID, PersonName, PersonPhoneNumber) VALUES (?, ?, ?)''', (2, "Beast", "111-222-3333"))
        cursor.execute('''INSERT INTO Person (PersonID, PersonName, PersonPhoneNumber) VALUES (?, ?, ?)''', (3, "B", "111-222-3333"))
    except sqlite3.IntegrityError as err:
        print(f"{err}. Duplicate exist.")

    conn.commit()
    #cursor.execute(f'DROP TABLE IF EXISTS PersonInfo')

    cursor.execute('SELECT PersonID FROM Person WHERE PersonName = ? AND PersonPhoneNumber = ?', ("Beast", "111-222-3333"))
    r = cursor.fetchone()
    print(r, "okay")

    # cursor.execute('''UPDATE Person SET PersonName = ? WHERE PersonID == ?''', ("Johnny", 3))
    try:
        cursor.execute('SELECT PersonID, PersonName FROM Person')
        rresult = cursor.fetchall()
        print(rresult)
    except Exception as err:
        print(err, "okay")
        print("yte")
    #person_id, name = list(rresult)
    #print(f"ID: {person_id}, Name: {name}")

    

    try:
        cursor.execute('''UPDATE Person Set PersonName = ? Where PersonID == ?''', ("Beast", 20))
        result = cursor.fetchall()  
        print(result)
    except sqlite3.Error:
        print("Nope")

    sd = dd()

    print("Here", sd, "and", len(sd[1]))

        
    # result = list(cursor.fetchone())
    # print(result)

def dd():
    p1 = [1,2,3,4]
    p2 = [1,2]
    return p1, p2
    
if __name__ == '__main__':
    main()