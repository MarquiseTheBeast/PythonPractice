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

    special_people_table = '''CREATE TABLE IF NOT EXISTS SpecialPerson (SpecialPersonID INTEGER PRIMARY KEY NOT NULL,PersonName TEXT NOT NULL, FOREIGN KEY(PersonName) REFERENCES Person(PersonName))'''
    cursor.execute(special_people_table)

    # Insert values into table
    try:
        cursor.execute('''INSERT INTO Person (PersonID, PersonName, PersonPhoneNumber) VALUES (?, ?, ?)''', (1, "Marquise", "111-222-3333"))
        cursor.execute('''INSERT INTO Person (PersonID, PersonName, PersonPhoneNumber) VALUES (?, ?, ?)''', (2, "Beast", "444-555-6666"))
        cursor.execute('''INSERT INTO Person (PersonID, PersonName, PersonPhoneNumber) VALUES (?, ?, ?)''', (3, "B", "444-999-7777"))
    except:
        print("Already exists")

    conn.commit()
    #cursor.execute(f'DROP TABLE IF EXISTS PersonInfo')

    cursor.execute('''UPDATE Person SET PersonName = ? WHERE PersonID == ?''', ("Johnny", 3))

    cursor.execute('SELECT PersonID, PersonName FROM Person')
    rresult = cursor.fetchall()
    print(rresult)
    #person_id, name = list(rresult)
    #print(f"ID: {person_id}, Name: {name}")

    

    try:
        cursor.execute('SELECT PersonID FROM Person where PersonName = ?', ('B',))
        result = cursor.fetchall()  
        print(result)
    except sqlite3.Error as err:
        print(err)
    except:
        print("No")
        
    # result = list(cursor.fetchone())
    # print(result)
    conn.commit()
    conn.close()
    
if __name__ == '__main__':
    main()