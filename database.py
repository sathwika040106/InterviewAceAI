import sqlite3


DATABASE = "interviewace.db"


# ==========================
# Connect to Database
# ==========================

def connect():
    return sqlite3.connect(DATABASE)


# ==========================
# Create Tables
# ==========================

def create_tables():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS profile (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT,

        email TEXT,

        phone TEXT,

        college TEXT,

        branch TEXT,

        cgpa TEXT,

        skills TEXT

    )
    """)
    cursor.execute("""
CREATE TABLE IF NOT EXISTS interview_history(

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    interview_type TEXT,

    score TEXT,

    date TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)
""")

    conn.commit()
    conn.close()


# ==========================
# Save Profile
# ==========================

def save_profile(name, email, phone, college, branch, cgpa, skills):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO profile
    (name, email, phone, college, branch, cgpa, skills)

    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (

        name,
        email,
        phone,
        college,
        branch,
        cgpa,
        skills

    ))

    conn.commit()
    conn.close()


# ==========================
# Get Latest Profile
# ==========================

def get_profile():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        name,
        email,
        phone,
        college,
        branch,
        cgpa,
        skills

    FROM profile

    ORDER BY id DESC

    LIMIT 1
    """)

    data = cursor.fetchone()

    conn.close()

    return data
def save_interview(interview_type, score):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO interview_history
        (interview_type, score)

        VALUES (?,?)
    """, (
        interview_type,
        score
    ))

    conn.commit()
    conn.close()
def get_history():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT interview_type,
               score,
               date

        FROM interview_history

        ORDER BY id DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data
def total_interviews():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM interviews")

    total = cursor.fetchone()[0]

    conn.close()

    return total


def average_score():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT AVG(score) FROM interviews")

    score = cursor.fetchone()[0]

    conn.close()

    if score is None:
        return 0

    return round(score, 2)


def company_statistics():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT company,
               COUNT(*)
        FROM interviews
        GROUP BY company
    """)

    data = cursor.fetchall()

    conn.close()

    return data


# ==========================
# Delete All Profiles (Optional)
# ==========================

def clear_profiles():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM profile")

    conn.commit()
    conn.close()


# ==========================
# Main
# ==========================

if __name__ == "__main__":

    create_tables()

    print("✅ Database Created Successfully!")

    profile = get_profile()

    print("Latest Profile:")

    print(profile)