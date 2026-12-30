
import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
from datetime import datetime

def overlaps(a, b):
    def rng(s):
        return [datetime.strptime(x.strip(), "%I:%M %p") for x in s.split("-")]
    (s1, e1), (s2, e2) = rng(a), rng(b)
    return s1 < e2 and s2 < e1
from streamlit_autorefresh import st_autorefresh
from streamlit_mic_recorder import speech_to_text

st.set_page_config(
    page_title="Campus AI",
    page_icon="🎓",
    layout="wide"
)

# LOGIN PAGE - MUST COME BEFORE DASHBOARD

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_role" not in st.session_state:
    st.session_state.user_role = ""

if not st.session_state.logged_in:

    st.title("🎓 CAMPUS AI")
    st.subheader("Login to Continue")

    role = st.selectbox("Select Role", ["Student", "Admin"])

    username = st.text_input("Username")

    password = st.text_input("Password", type="password")

    if st.button("Login"):

        if role == "Student" and username == "student" and password == "1234":
            st.session_state.logged_in = True
            st.session_state.user_role = "Student"
            st.rerun()

        elif role == "Admin" and username == "admin" and password == "admin123":
            st.session_state.logged_in = True
            st.session_state.user_role = "Admin"
            st.rerun()

        else:
            st.error("Invalid Login Details")

    st.stop()

# DASHBOARD WILL LOAD ONLY AFTER LOGIN


# PASTE THE LOGIN CODE HERE

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_role" not in st.session_state:
    st.session_state.user_role = ""

if not st.session_state.logged_in:

    st.title("🎓 CAMPUS AI LOGIN")

    role = st.selectbox("Login As", ["Student", "Admin"])
    username = st.text_input("Enter Username")
    password = st.text_input("Enter Password", type="password")

    if st.button("Login"):

        if role == "Student" and username == "student" and password == "1234":
            st.session_state.logged_in = True
            st.session_state.user_role = "Student"
            st.rerun()

        elif role == "Admin" and username == "admin" and password == "admin123":
            st.session_state.logged_in = True
            st.session_state.user_role = "Admin"
            st.rerun()

        else:
            st.error("Incorrect username or password!")

    st.stop()

# YOUR EXISTING CAMPUS AI PROJECT CODE STARTS HERE
st.title("🎓 AI-Powered Campus Optimization")


# -----------------------------------
# STUDENT & ADMIN LOGIN SYSTEM
# -----------------------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_role" not in st.session_state:
    st.session_state.user_role = ""

if not st.session_state.logged_in:

    st.title("🎓 Campus AI Login")
    st.write("Welcome to AI-Powered Campus Optimization")

    role = st.selectbox(
        "Select Login Type",
        ["Student", "Admin"]
    )

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        if role == "Student":
            if username == "student" and password == "1234":

                st.session_state.logged_in = True
                st.session_state.user_role = "Student"
                st.rerun()

            else:
                st.error("Invalid Student Login Details")

        elif role == "Admin":
            if username == "admin" and password == "admin123":

                st.session_state.logged_in = True
                st.session_state.user_role = "Admin"
                st.rerun()

            else:
                st.error("Invalid Admin Login Details")

    st.stop()

# -----------------------------------
# AFTER SUCCESSFUL LOGIN
# -----------------------------------

st.sidebar.success(
    "Logged in as " + st.session_state.user_role
)

# -----------------------------------
# ROLE BASED DASHBOARD NAVIGATION
# -----------------------------------

role = st.session_state.user_role

st.sidebar.title("🎓 Campus AI")

if role == "Student":

    st.sidebar.subheader("Student Dashboard")

    page = st.sidebar.radio(
        "Choose Feature",
        [
            "Home",
            "Room Locator",
            "Classroom Recommendation",
            "Campus Chatbot",
            "Voice Assistant"
        ]
    )

else:

    st.sidebar.subheader("Admin Dashboard")

    page = st.sidebar.radio(
        "Choose Feature",
        [
            "Home",
            "Room Management",
            "Timetable Management",
            "Campus Analytics",
            "Download Reports"
        ]
    )

st.title("🎓 " + role + " Dashboard")
st.write("Welcome to Campus AI!")


if st.sidebar.button("Logout"):

    st.session_state.logged_in = False
    st.session_state.user_role = ""
    st.rerun()


st.title("🎓 AI-Powered Campus Optimization")
st.subheader("Voice Assistant | Smart Chatbot | Classroom Recommendation")

# -----------------------------------
# CAMPUS DATABASE
# -----------------------------------

classrooms = [
    # RKB BLOCK
    {"Room": "NBL 101 DSA LAB", "Capacity": 25, "Block": "RKB", "Floor": "Not specified", "Status": "Available", "Occupied By": ""},
    {"Room": "NBL 102", "Capacity": 50, "Block": "RKB", "Floor": "Not specified", "Status": "Occupied", "Occupied By": "5th Sem CSE"},
    {"Room": "NBL 103 WashRoom", "Capacity": 2, "Block": "RKB", "Floor": "Not specified", "Status": "Available", "Occupied By": ""},
    {"Room": "NBL 104", "Capacity": 50, "Block": "RKB", "Floor": "Not specified", "Status": "Occupied", "Occupied By": "5th Sem ECE"},
    {"Room": "NBL 105", "Capacity": 50, "Block": "RKB", "Floor": "Not specified", "Status": "Available", "Occupied By": ""},

    # MAK BLOCK
    {"Room": "201 LH", "Capacity": 60, "Block": "MAK", "Floor": "Not specified", "Status": "Occupied", "Occupied By": "3rd CSE"},
    {"Room": "204 LH", "Capacity": 50, "Block": "MAK", "Floor": "Not specified", "Status": "Available", "Occupied By": ""},
    {"Room": "203 LH", "Capacity": 60, "Block": "MAK", "Floor": "Not specified", "Status": "Occupied", "Occupied By": "1st CSE"},
    {"Room": "202 LH", "Capacity": 50, "Block": "MAK", "Floor": "Not specified", "Status": "Occupied", "Occupied By": ""},

    # HNS BLOCK - GROUND FLOOR
    {"Room": "G-02 Physics Lab", "Capacity": None, "Block": "HNS", "Floor": "Ground Floor", "Status": "Available", "Occupied By": ""},
    {"Room": "G-02 Chemistry Lab", "Capacity": None, "Block": "HNS", "Floor": "Ground Floor", "Status": "Available", "Occupied By": ""},
    {"Room": "G-13 Reference Section Library", "Capacity": None, "Block": "HNS", "Floor": "Ground Floor", "Status": "Available", "Occupied By": ""},

    # HNS BLOCK - FIRST FLOOR
    {"Room": "102 Staff Room", "Capacity": None, "Block": "HNS", "Floor": "First Floor", "Status": "Occupied", "Occupied By": "Staff"},
    {"Room": "104 Lecture Hall", "Capacity": 50, "Block": "HNS", "Floor": "First Floor", "Status": "Occupied", "Occupied By": "Section A - 50 Members"},
    {"Room": "105 Lecture Hall", "Capacity": 50, "Block": "HNS", "Floor": "First Floor", "Status": "Occupied", "Occupied By": "Section B - 50 Members"},
    {"Room": "106 Computer Lab and ECE Lab", "Capacity": None, "Block": "HNS", "Floor": "First Floor", "Status": "Available", "Occupied By": ""},

    # HNS BLOCK - SECOND FLOOR
    {"Room": "103 Lecture Hall", "Capacity": 60, "Block": "HNS", "Floor": "Second Floor", "Status": "Available", "Occupied By": ""},
    {"Room": "203 IS Lab", "Capacity": None, "Block": "HNS", "Floor": "Second Floor", "Status": "Available", "Occupied By": ""},
    {"Room": "204 CS Lab", "Capacity": 25, "Block": "HNS", "Floor": "Second Floor", "Status": "Available", "Occupied By": ""},
    {"Room": "205 Seminar Hall", "Capacity": 250, "Block": "HNS", "Floor": "Second Floor", "Status": "Available", "Occupied By": ""}
]

df = pd.DataFrame(classrooms)

# -----------------------------------
# DASHBOARD
# -----------------------------------

total_rooms = len(df)
available_rooms_count = len(df[df["Status"] == "Available"])
occupied_rooms_count = len(df[df["Status"] == "Occupied"])

col1, col2, col3 = st.columns(3)

col1.metric("Total Rooms", total_rooms)
col2.metric("Available Rooms", available_rooms_count)
col3.metric("Occupied Rooms", occupied_rooms_count)

st.divider()

# -----------------------------------
# CAMPUS ROOM DETAILS
# -----------------------------------

st.header("🏢 Campus Room Details")

selected_block = st.selectbox(
    "Select Block",
    ["All Blocks", "RKB", "MAK", "HNS"]
)

selected_status = st.selectbox(
    "Select Room Status",
    ["All", "Available", "Occupied"]
)

selected_floor = st.selectbox(
    "Select Floor",
    ["All Floors", "Ground Floor", "First Floor", "Second Floor", "Not specified"]
)

filtered_df = df.copy()

if selected_block != "All Blocks":
    filtered_df = filtered_df[filtered_df["Block"] == selected_block]

if selected_status != "All":
    filtered_df = filtered_df[filtered_df["Status"] == selected_status]

if selected_floor != "All Floors":
    filtered_df = filtered_df[filtered_df["Floor"] == selected_floor]

st.dataframe(filtered_df, use_container_width=True, hide_index=True)

# -----------------------------------
# SMART CLASSROOM RECOMMENDATION
# -----------------------------------

st.divider()
st.header("🎯 Smart Classroom Recommendation")

student_count = st.number_input(
    "Enter the number of students:",
    min_value=1,
    max_value=500,
    value=50,
    step=1
)

if st.button("Find Best Classroom"):

    suitable_rooms = df[
        (df["Status"] == "Available") &
        (df["Capacity"].notna()) &
        (df["Capacity"] >= student_count)
    ]

    suitable_rooms = suitable_rooms[
        suitable_rooms["Room"].str.contains(
            "LH|Lecture Hall|Seminar Hall",
            case=False,
            regex=True
        )
    ]

    if not suitable_rooms.empty:

        best_room = suitable_rooms.sort_values(
            by="Capacity"
        ).iloc[0]

        st.success("Best Suitable Classroom Found!")

        st.write("🏫 Room:", best_room["Room"])
        st.write("👥 Capacity:", int(best_room["Capacity"]))
        st.write("🏢 Block:", best_room["Block"])
        st.write("🏬 Floor:", best_room["Floor"])
        st.write("✅ Status:", best_room["Status"])

    else:
        st.warning(
            "No available lecture hall can accommodate "
            "this number of students."
        )

# -----------------------------------
# CHATBOT FUNCTION
# -----------------------------------

def campus_chatbot(question):

    q = question.lower().strip()

    # CLASSROOM RECOMMENDATION
    if "find a room for" in q or "classroom for" in q or "students" in q:

        numbers = [int(word) for word in q.split() if word.isdigit()]

        if numbers:
            count = numbers[0]

            rooms = df[
                (df["Status"] == "Available") &
                (df["Capacity"].notna()) &
                (df["Capacity"] >= count)
            ]

            rooms = rooms[
                rooms["Room"].str.contains(
                    "LH|Lecture Hall|Seminar Hall",
                    case=False,
                    regex=True
                )
            ]

            if not rooms.empty:
                best = rooms.sort_values(by="Capacity").iloc[0]

                return (
                    f"Best classroom for {count} students is "
                    f"{best['Room']} in {best['Block']} block, "
                    f"{best['Floor']}. Capacity is "
                    f"{int(best['Capacity'])}."
                )

            return "Sorry, no suitable available lecture hall was found."

    # ROOM SEARCH
    for index, row in df.iterrows():

        room_name = row["Room"].lower()

        if room_name in q:

            return (
                f"{row['Room']} is in {row['Block']} block, "
                f"{row['Floor']}. Status is {row['Status']}. "
                f"Capacity is {row['Capacity']}."
            )

    # LAB SEARCH
    if "physics" in q:
        return "Physics Lab is in HNS Block, Ground Floor. It is available."

    if "chemistry" in q:
        return "Chemistry Lab is in HNS Block, Ground Floor. It is available."

    if "dsa" in q:
        return "DSA Lab is NBL 101 in RKB Block. It is available. Capacity is 25."

    if "computer lab" in q or "ece lab" in q:
        return "Computer Lab and ECE Lab are in HNS Block, First Floor. They are available."

    if "is lab" in q:
        return "IS Lab is in HNS Block, Second Floor. It is available."

    if "cs lab" in q:
        return "CS Lab is room 204 in HNS Block, Second Floor. It is available. Capacity is 25."

    if "library" in q:
        return "Reference Section Library is G-13 in HNS Block, Ground Floor. It is available."

    if "seminar" in q:
        return "Seminar Hall is room 205 in HNS Block, Second Floor. It is available. Capacity is 250."

    # FLOOR SEARCH
    if "ground floor" in q:
        rooms = df[df["Floor"] == "Ground Floor"]
        return "Ground Floor rooms: " + ", ".join(rooms["Room"].tolist())

    if "first floor" in q:
        rooms = df[df["Floor"] == "First Floor"]
        return "First Floor rooms: " + ", ".join(rooms["Room"].tolist())

    if "second floor" in q:
        rooms = df[df["Floor"] == "Second Floor"]
        return "Second Floor rooms: " + ", ".join(rooms["Room"].tolist())

    # BLOCK SEARCH
    if "hns" in q:
        rooms = df[df["Block"] == "HNS"]
        return "HNS Block rooms: " + ", ".join(rooms["Room"].tolist())

    if "rkb" in q:
        rooms = df[df["Block"] == "RKB"]
        return "RKB Block rooms: " + ", ".join(rooms["Room"].tolist())

    if "mak" in q:
        rooms = df[df["Block"] == "MAK"]
        return "MAK Block rooms: " + ", ".join(rooms["Room"].tolist())

    # AVAILABLE ROOMS
    if "available" in q:
        rooms = df[df["Status"] == "Available"]
        return "Available rooms: " + ", ".join(rooms["Room"].tolist())

    # OCCUPIED ROOMS
    if "occupied" in q:
        rooms = df[df["Status"] == "Occupied"]
        return "Occupied rooms: " + ", ".join(rooms["Room"].tolist())

    # GENERAL QUESTIONS
    if "hello" in q or "hi" in q:
        return "Hello! Welcome to Campus AI. Ask me about classrooms, labs, blocks, floors or room availability."

    if "how many rooms" in q or "total rooms" in q:
        return f"Our campus database currently contains {total_rooms} room entries."

    if "help" in q:
        return "You can ask where a lab is, which rooms are available, show a block, show a floor, or find a classroom for a given number of students."

    return "Sorry, I couldn't understand. Try asking about a classroom, lab, block, floor or availability."

# -----------------------------------
# CHATBOT UI
# -----------------------------------

st.divider()
st.header("🤖 Campus AI Chatbot")

user_question = st.text_input(
    "Ask your campus question:",
    placeholder="Example: Where is the Physics Lab?"
)

if st.button("Ask Campus AI"):

    if user_question.strip():

        answer = campus_chatbot(user_question)

        st.write("🤖", answer)

        # TEXT TO SPEECH
        safe_answer = answer.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("'", "\\'")

        components.html(
            f"""
            <script>
            var msg = new SpeechSynthesisUtterance('{safe_answer}');
            msg.lang = 'en-IN';
            window.speechSynthesis.cancel();
            window.speechSynthesis.speak(msg);
            </script>
            """,
            height=0
        )

# -----------------------------------
# VOICE ASSISTANT
# -----------------------------------

st.divider()
st.header("🎤 Voice Assistant")

st.write("Click the microphone and ask a campus question.")

voice_text = speech_to_text(
    language="en",
    use_container_width=True,
    just_once=True
)

if voice_text:

    st.write("🗣️ You said:", voice_text)

    voice_answer = campus_chatbot(voice_text)

    st.success("🤖 Campus AI: " + voice_answer)

    safe_voice_answer = voice_answer.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("'", "\\'")

    components.html(
        f"""
        <script>
        var msg = new SpeechSynthesisUtterance('{safe_voice_answer}');
        msg.lang = 'en-IN';
        window.speechSynthesis.cancel();
        window.speechSynthesis.speak(msg);
        </script>
        """,
        height=0
    )

st.divider()
st.caption("AI-Powered Campus Optimization | Mini Project")

# -----------------------------------
# VISUAL CAMPUS MAP & ROOM LOCATOR
# -----------------------------------

st.divider()
st.header("🗺️ Visual Campus Map & Room Locator")

map_block = st.selectbox(
    "Choose Campus Block",
    ["RKB", "MAK", "HNS"],
    key="map_block"
)

map_floor = st.selectbox(
    "Choose Floor",
    ["All Floors", "Ground Floor", "First Floor", "Second Floor", "Not specified"],
    key="map_floor"
)

map_data = df[df["Block"] == map_block]

if map_floor != "All Floors":
    map_data = map_data[map_data["Floor"] == map_floor]

st.subheader(f"📍 {map_block} Block")

if map_data.empty:
    st.warning("No rooms found for this block and floor.")

else:
    st.write("Select a room to view its details.")

    selected_room = st.selectbox(
        "Choose Room",
        map_data["Room"].tolist(),
        key="selected_room"
    )

    room_details = map_data[
        map_data["Room"] == selected_room
    ].iloc[0]

    st.info(
        f"""
        🏫 Room: {room_details['Room']}

        🏢 Block: {room_details['Block']}

        🏬 Floor: {room_details['Floor']}

        👥 Capacity: {room_details['Capacity']}

        📌 Status: {room_details['Status']}
        """
    )

    st.subheader("🏢 Floor Room Directory")

    st.dataframe(
        map_data[["Room", "Capacity", "Status"]],
        use_container_width=True,
        hide_index=True
    )
    
# -----------------------------------
# SMART TIMETABLE & CONFLICT DETECTION
# -----------------------------------

st.divider()
st.header("📅 Smart Timetable & Classroom Allocation")

# Store timetable during app session
if "timetable" not in st.session_state:
    st.session_state.timetable = []

st.subheader("📝 Schedule a New Class")

subject = st.text_input(
    "Enter Subject Name",
    key="tt_subject"
)

class_name = st.text_input(
    "Enter Class / Section",
    key="tt_class"
)
academic_year = st.selectbox(
    "Select Engineering Year",
    [
        "1st Year Engineering",
        "2nd Year Engineering",
        "3rd Year Engineering",
        "4th Year Engineering"
    ],
    key="academic_year"
)

student_strength = st.number_input(
    "Number of Students",
    min_value=1,
    max_value=500,
    value=50,
    key="tt_strength"
)

day = st.selectbox(
    "Select Day",
    ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
    key="tt_day"
)

time_slot = st.selectbox(
    "Select Time Slot",
    [
        "9:00 AM - 10:00 AM",
        "10:00 AM - 11:00 AM",
        "11:00 AM - 12:00 PM",
        "12:00 PM - 1:00 PM",
        "2:00 PM - 3:00 PM",
        "3:00 PM - 4:00 PM"
    ],
    key="tt_time"
)
# -----------------------------------
# LOAD 1ST YEAR COLLEGE TIMETABLE
# -----------------------------------

st.divider()
st.subheader("📅 Load 1st Year College Timetable")

st.info("1st Semester B.E. CSE & ISE - Chemistry Cycle 2026-27")

first_year_room = st.selectbox(
    "Select Classroom for 1st Semester",
    df["Room"].dropna().unique().tolist(),
    key="first_year_room"
)

first_year_strength = st.number_input(
    "1st Year Student Strength",
    min_value=1,
    value=60,
    key="first_year_strength"
)

first_year_timetable = {
    "Monday": [
        ("9:00 AM - 9:55 AM", "1BAIA103 - Introduction to AI"),
        ("9:55 AM - 10:50 AM", "1BPLC105B / 1BPLC105E - Programming"),
        ("11:05 AM - 12:00 PM", "1BESC104D - Mechanical Engineering"),
        ("12:00 PM - 12:55 PM", "1BCHES102 - Applied Chemistry"),
        ("1:30 PM - 2:20 PM", "1BMATS101 - Mathematics"),
        ("2:20 PM - 3:10 PM", "BICO107 - Indian Constitution"),
        ("3:10 PM - 4:00 PM", "1BENG106 - Communication Skills"),
        ("4:00 PM - 5:00 PM", "1BMATS101 - Mathematics Remedial"),
    ],

    "Tuesday": [
        ("9:00 AM - 9:55 AM", "1BESC104D - Mechanical Engineering"),
        ("9:55 AM - 10:50 AM", "1BCHES102 - Applied Chemistry"),
        ("11:05 AM - 12:00 PM", "Chemistry Lab - B1 / Python-C Lab - B2"),
        ("12:00 PM - 12:55 PM", "Chemistry Lab / Python-C Lab"),
        ("1:30 PM - 2:20 PM", "Python-C Programming Lab"),
        ("2:20 PM - 3:10 PM", "Sports"),
        ("3:10 PM - 4:00 PM", "Sports"),
        ("4:00 PM - 5:00 PM", "1BPLC105B - Programming Remedial"),
    ],

    "Wednesday": [
        ("9:00 AM - 9:55 AM", "Python-C Programming"),
        ("9:55 AM - 10:50 AM", "1BCHES102 - Applied Chemistry"),
        ("11:05 AM - 12:00 PM", "1BAIA103 - Introduction to AI"),
        ("12:00 PM - 12:55 PM", "1BMATS101 - Mathematics"),
        ("1:30 PM - 2:20 PM", "1BESC104D - Mechanical Engineering"),
        ("2:20 PM - 3:10 PM", "Chemistry Lab B2 / Python-C Lab B1"),
        ("3:10 PM - 4:00 PM", "BICO107 - Indian Constitution"),
        ("4:00 PM - 5:00 PM", "BICO107 - Remedial"),
    ],

    "Thursday": [
        ("9:00 AM - 9:55 AM", "1BESC104D - Mechanical Engineering"),
        ("9:55 AM - 10:50 AM", "1BCHES102 - Applied Chemistry"),
        ("11:05 AM - 12:00 PM", "Python-C Programming"),
        ("12:00 PM - 12:55 PM", "1BIDTL158 - Innovation Lab"),
        ("1:30 PM - 2:20 PM", "1BAIA103 - Introduction to AI"),
        ("2:20 PM - 3:10 PM", "1BMATS101 - Mathematics"),
        ("3:10 PM - 4:00 PM", "1BENG106 - Communication Skills"),
        ("4:00 PM - 5:00 PM", "1BESC104D - Remedial"),
    ],

    "Friday": [
        ("9:00 AM - 9:55 AM", "1BCHES102 - Applied Chemistry"),
        ("9:55 AM - 10:50 AM", "BICO107 - Indian Constitution"),
        ("11:05 AM - 12:00 PM", "1BMATS101 - Mathematics"),
        ("12:00 PM - 12:55 PM", "1BAIA103 - Introduction to AI"),
        ("2:20 PM - 3:10 PM", "1BAIA103 - Introduction to AI"),
        ("3:10 PM - 4:00 PM", "Mentoring"),
        ("4:00 PM - 5:00 PM", "1BIDTL158 - Remedial"),
    ],

    "Saturday": [
        ("9:00 AM - 9:55 AM", "1BMATS101 Lab - B1 CS / 1BIDTL158 - B2 SH"),
        ("11:05 AM - 12:00 PM", "1BMATS101 Lab - B2 CS / 1BIDTL158 - B1 SH"),
        ("1:30 PM - 2:20 PM", "Tutorial Class"),
        ("2:20 PM - 3:10 PM", "Tutorial Class"),
    ],
}

if st.button("Load 1st Year Timetable", key="load_first_year"):

    room_details = df[df["Room"] == first_year_room].iloc[0]

    added_count = 0

    for day, periods in first_year_timetable.items():

        for time_slot, subject_name in periods:

            already_exists = any(
                schedule.get("Year") == "1st Year Engineering"
                and schedule.get("Day") == day
                and schedule.get("Time") == time_slot
                and schedule.get("Room") == first_year_room
                for schedule in st.session_state.timetable
            )

            if not already_exists:

                new_schedule = {
                    "Subject": subject_name,
                    "Class": "1st Semester CSE & ISE",
                    "Year": "1st Year Engineering",
                    "Students": int(first_year_strength),
                    "Day": day,
                    "Time": time_slot,
                    "Room": first_year_room,
                    "Block": room_details["Block"]
                }

                st.session_state.timetable.append(new_schedule)
                added_count += 1

    st.success(f"Added {added_count} 1st Year timetable periods!")

        # Display 1st Year subjects only once
    first_year_rows = []

    seen_subjects = set()

    for day, periods in first_year_timetable.items():

        for time_slot, subject_name in periods:

            if subject_name not in seen_subjects:

                seen_subjects.add(subject_name)

                first_year_rows.append({
                    "Year": "1st Year Engineering",
                    "Subject": subject_name
                })

    first_year_df = pd.DataFrame(first_year_rows)

    st.subheader("📋 1st Year Subjects")

    st.dataframe(
        first_year_df,
        use_container_width=True,
        hide_index=True
    )
# -----------------------------------
# LOAD 2ND YEAR COLLEGE TIMETABLE
# -----------------------------------

st.divider()
st.subheader("📅 Load 2nd Year College Timetable")

st.info("3rd Semester CSE & ISE - 2026-27")

second_year_room = st.selectbox(
    "Select Classroom for 3rd Semester",
    df["Room"].dropna().unique().tolist(),
    key="second_year_room"
)

second_year_strength = st.number_input(
    "2nd Year Student Strength",
    min_value=1,
    value=60,
    key="second_year_strength"
)

second_year_timetable = {
    "Monday": [
        ("9:00 AM - 9:55 AM", "BCS303 - Digital Design"),
        ("9:55 AM - 10:50 AM", "BMATCS301 - Mathematics"),
        ("11:05 AM - 12:00 PM", "BCS305 - Data Structures"),
        ("12:00 PM - 12:55 PM", "BCS302 - Object Oriented Programming"),
        ("1:30 PM - 2:20 PM", "BCS304 - Operating Systems Lab"),
        ("2:20 PM - 3:10 PM", "BCS304 - Operating Systems Lab"),
        ("3:10 PM - 4:00 PM", "Mentoring"),
        ("4:00 PM - 5:00 PM", "BMATCS301 - Mathematics Remedial"),
    ],

    "Tuesday": [
        ("9:00 AM - 9:55 AM", "BCS302 - Object Oriented Programming"),
        ("9:55 AM - 10:50 AM", "BCS304 - Operating Systems"),
        ("11:05 AM - 12:00 PM", "BMATCS301 - Mathematics"),
        ("12:00 PM - 12:55 PM", "BCS305 - Data Structures"),
        ("1:30 PM - 2:20 PM", "BCS303 - Digital Design"),
        ("2:20 PM - 3:10 PM", "Data Structures Lab"),
        ("3:10 PM - 4:00 PM", "Data Structures Lab"),
        ("4:00 PM - 5:00 PM", "BCS302 - OOP Remedial"),
    ],

    "Wednesday": [
        ("9:00 AM - 9:55 AM", "BCS303 - Digital Design"),
        ("9:55 AM - 10:50 AM", "BMATCS301 - Mathematics"),
        ("11:05 AM - 12:00 PM", "BCS304 - Operating Systems"),
        ("12:00 PM - 12:55 PM", "BCS302 - Object Oriented Programming"),
        ("1:30 PM - 2:20 PM", "BCS305 - Data Structures"),
        ("2:20 PM - 3:10 PM", "BCS302 - OOP"),
        ("3:10 PM - 4:00 PM", "Student Club Activity"),
        ("4:00 PM - 5:00 PM", "BCS303 - Digital Design Remedial"),
    ],

    "Thursday": [
        ("9:00 AM - 9:55 AM", "BCS304 - Operating Systems"),
        ("9:55 AM - 10:50 AM", "BMATCS301 - Mathematics"),
        ("11:05 AM - 12:00 PM", "BCS304 - Operating Systems Lab"),
        ("12:00 PM - 12:55 PM", "BCS304 - Operating Systems Lab"),
        ("1:30 PM - 2:20 PM", "BCS305 - Data Structures"),
        ("2:20 PM - 3:10 PM", "Physical Education and Sports"),
        ("3:10 PM - 4:00 PM", "Physical Education and Sports"),
        ("4:00 PM - 5:00 PM", "BCS304 - OS Remedial"),
    ],

    "Friday": [
        ("9:00 AM - 9:55 AM", "Data Structures Lab"),
        ("9:55 AM - 10:50 AM", "Data Structures Lab"),
        ("11:05 AM - 12:00 PM", "Data Structures Lab"),
        ("12:00 PM - 12:55 PM", "Data Structures Lab"),
        ("2:20 PM - 3:10 PM", "BCS303 - Digital Design"),
        ("3:10 PM - 4:00 PM", "BCS304 - Operating Systems"),
        ("4:00 PM - 5:00 PM", "BCS306 - Remedial"),
    ],
}

if st.button("Load 2nd Year Timetable", key="load_second_year"):

    room_details = df[df["Room"] == second_year_room].iloc[0]

    added_count = 0

    for day, periods in second_year_timetable.items():

        for time_slot, subject_name in periods:

            new_schedule = {
                "Subject": subject_name,
                "Class": "3rd Semester CSE & ISE",
                "Year": "2nd Year Engineering",
                "Students": int(second_year_strength),
                "Day": day,
                "Time": time_slot,
                "Room": second_year_room,
                "Block": room_details["Block"]
            }

            st.session_state.timetable.append(new_schedule)
            added_count += 1

    st.success(f"Added {added_count} timetable periods!")

        # Display 2nd Year subjects only once
    second_year_rows = []

    for day, periods in second_year_timetable.items():

        seen_subjects = set()

        for time_slot, subject_name in periods:

            if subject_name not in seen_subjects:

                seen_subjects.add(subject_name)

                second_year_rows.append({
                    "Year": "2nd Year Engineering",
                    "Subject": subject_name
                })

    second_year_df = pd.DataFrame(second_year_rows)

    st.subheader("📋 2nd Year Subjects")

    st.dataframe(
        second_year_df,
        use_container_width=True,
        hide_index=True
    )
# -----------------------------------
# LOAD 3RD YEAR COLLEGE TIMETABLE
# -----------------------------------

st.divider()
st.subheader("📅 Load 3rd Year College Timetable")

st.info("5th Semester CSE-ISE timetable for 2026-27")

room_options = df["Room"].dropna().unique().tolist()

selected_room = st.selectbox(
    "Select the classroom assigned to 5th Semester CSE-ISE",
    room_options,
    key="third_year_room"
)

class_strength = st.number_input(
    "Enter 3rd Year Student Strength",
    min_value=1,
    value=60,
    key="third_year_strength"
)

third_year_timetable = {
    "Monday": [
        ("9:00 AM - 9:55 AM", "BCS503 - Theory of Computation"), 
        ("9:55 AM - 10:50 AM", "BRMK557 - Research Methodology and IPR"),
        ("11:05 AM - 12:00 PM", "BCS502 - Computer Networks"),
        ("12:00 PM - 12:55 PM", "BCS501 - Software Engineering"),
        ("1:30 PM - 2:20 PM", "BCS515C - Unix"),
        ("2:20 PM - 3:10 PM", "BCS503 - Theory of Computation"),
    ],

    "Tuesday": [
        ("9:00 AM - 9:55 AM", "BCS502 - Computer Networks"),
        ("9:55 AM - 10:50 AM", "BCS515C - Unix"),
        ("11:05 AM - 12:00 PM", "BCS501 - Software Engineering"),
        ("12:00 PM - 12:55 PM", "BRMK557 - Research Methodology and IPR"),
        ("1:30 PM - 2:20 PM", "BCS503 - Theory of Computation"),
        ("2:20 PM - 3:10 PM", "BPEK559 - Physical Education"),
    ],

    "Wednesday": [
        ("9:00 AM - 9:55 AM", "BCS508 - Environmental Studies"),
        ("9:55 AM - 10:50 AM", "BCS502 - Computer Networks"),
        ("11:05 AM - 12:00 PM", "BCS503 - Theory of Computation"),
        ("12:00 PM - 12:55 PM", "BCS586 - Mini Project"),
        ("1:30 PM - 2:20 PM", "BRMK557 - Research Methodology and IPR"),
    ],

    "Thursday": [
        ("9:00 AM - 9:55 AM", "BCS515C - Unix"),
        ("9:55 AM - 10:50 AM", "BCS503 - Theory of Computation"),
        ("11:05 AM - 12:00 PM", "BCS501 - Software Engineering"),
        ("12:00 PM - 12:55 PM", "BCS586 - Mini Project"),
        ("1:30 PM - 2:20 PM", "BCS502 - Computer Networks"),
    ],

    "Friday": [
        ("9:00 AM - 9:55 AM", "BCS508 - Environmental Studies"),
        ("9:55 AM - 10:50 AM", "BCS515C - Unix"),
        ("11:05 AM - 12:00 PM", "BRMK557 - Research Methodology and IPR"),
    ],

    "Saturday": [
        ("9:00 AM - 9:55 AM", "BCS501 - Software Engineering"),
        ("9:55 AM - 10:50 AM", "BCS508 - Environmental Studies"),
        ("11:05 AM - 12:00 PM", "BCS515C - Unix"),
        ("12:00 PM - 12:55 PM", "BCS502 - Computer Networks"),
    ]
}
# -----------------------------------
# DISPLAY 3RD YEAR TIMETABLE
# -----------------------------------

st.subheader("📋 3rd Year Timetable")

third_year_rows = []

seen_subjects = set()

for d, periods in third_year_timetable.items():
    for t, subj in periods:
        if subj not in seen_subjects:
            seen_subjects.add(subj)
            third_year_rows.append({"Year": "3rd Year Engineering", "Day": d,
                "Time": t, "Subject": subj, "Classroom": selected_room})

third_year_df = pd.DataFrame(third_year_rows)

st.dataframe(
    third_year_df,
    use_container_width=True,
    hide_index=True
)
# -----------------------------------
# LOAD 4TH YEAR COLLEGE TIMETABLE
# -----------------------------------

st.divider()
st.subheader("📅 Load 4th Year College Timetable")

st.info("7th Semester A and B Sections - 2026-27")

room_options = df["Room"].dropna().unique().tolist()

room_a = st.selectbox(
    "Select Classroom for 7th Semester A Section",
    room_options,
    key="fourth_a_room"
)

room_b = st.selectbox(
    "Select Classroom for 7th Semester B Section",
    room_options,
    key="fourth_b_room"
)

strength_a = st.number_input(
    "A Section Student Strength",
    min_value=1,
    value=60,
    key="fourth_a_strength"
)

strength_b = st.number_input(
    "B Section Student Strength",
    min_value=1,
    value=60,
    key="fourth_b_strength"
)

fourth_year_timetable = {
    "A Section": {
        "Monday": [
            ("9:00 AM - 9:55 AM", "BCS701 IOT / BIS701 BDA"),
            ("9:55 AM - 10:50 AM", "BIS703 INS / BCS703 CNS"),
            ("11:05 AM - 12:00 PM", "BME755A"),
            ("12:00 PM - 12:55 PM", "BAD714D SNA / BCS714D BDA"),
            ("1:30 PM - 2:20 PM", "BCS702 PC"),
            ("2:20 PM - 3:10 PM", "AIML"),
            ("3:10 PM - 4:00 PM", "AIML"),
        ],
        "Tuesday": [
            ("9:00 AM - 9:55 AM", "BCS701 IOT / BIS701 BDA Lab"),
            ("9:55 AM - 10:50 AM", "BCS702 PC"),
            ("11:05 AM - 12:00 PM", "BCS701 IOT / BIS701 BDA"),
            ("12:00 PM - 12:55 PM", "BIS703 INS / BCS703 CNS"),
            ("1:30 PM - 2:20 PM", "BAD714D SNA / BCS714D BDA"),
            ("2:20 PM - 3:10 PM", "AIML"),
            ("3:10 PM - 4:00 PM", "AIML"),
        ],
        "Wednesday": [
            ("9:00 AM - 9:55 AM", "BIS703 INS / BCS703 CNS"),
            ("9:55 AM - 10:50 AM", "BCS701 IOT / BIS701 BDA"),
            ("11:05 AM - 12:00 PM", "BCS702 PC Lab"),
            ("12:00 PM - 12:55 PM", "BME755A"),
            ("1:30 PM - 2:20 PM", "BAD714D SNA / BCS714D BDA"),
            ("2:20 PM - 3:10 PM", "AIML"),
            ("3:10 PM - 4:00 PM", "AIML"),
            ("4:00 PM - 5:00 PM", "BCS702 PC Remedial"),
        ],
        "Thursday": [
            ("9:00 AM - 9:55 AM", "BCS702 PC"),
            ("9:55 AM - 10:50 AM", "BME755A"),
            ("11:05 AM - 12:00 PM", "BAD714D SNA / BCS714D BDA"),
            ("12:00 PM - 12:55 PM", "BIS703 INS / BCS703 CNS"),
            ("1:30 PM - 2:20 PM", "BCS702 PC"),
            ("2:20 PM - 3:10 PM", "AIML"),
            ("3:10 PM - 4:00 PM", "AIML"),
            ("4:00 PM - 5:00 PM", "BAD714D / BCS714D Remedial"),
        ],
    },

    "B Section": {
        "Monday": [
            ("9:00 AM - 9:55 AM", "BCS701 IOT / BIS701 BDA"),
            ("9:55 AM - 10:50 AM", "BIS703 INS / BCS703 CNS"),
            ("11:05 AM - 12:00 PM", "BCS702 PC Lab"),
            ("12:00 PM - 12:55 PM", "BAD714D SNA / BCS714D BDA"),
            ("1:30 PM - 2:20 PM", "BME755A"),
            ("2:20 PM - 3:10 PM", "AIML"),
            ("3:10 PM - 4:00 PM", "AIML"),
            ("4:00 PM - 5:00 PM", "BME654 Remedial"),
        ],
        "Tuesday": [
            ("9:00 AM - 9:55 AM", "BCS702 PC"),
            ("9:55 AM - 10:50 AM", "BME755A"),
            ("11:05 AM - 12:00 PM", "BCS701 IOT / BIS701 BDA"),
            ("12:00 PM - 12:55 PM", "BIS703 INS / BCS703 CNS"),
            ("1:30 PM - 2:20 PM", "BAD714D SNA / BCS714D BDA"),
            ("2:20 PM - 3:10 PM", "AIML"),
            ("3:10 PM - 4:00 PM", "AIML"),
            ("4:00 PM - 5:00 PM", "BCS601 CC / BIS601 FSD Remedial"),
        ],
        "Wednesday": [
            ("9:00 AM - 9:55 AM", "BIS703 INS / BCS703 CNS"),
            ("9:55 AM - 10:50 AM", "BCS701 IOT / BIS701 BDA"),
            ("11:05 AM - 12:00 PM", "BME755A"),
            ("12:00 PM - 12:55 PM", "BCS702 PC"),
            ("1:30 PM - 2:20 PM", "BAD714D SNA / BCS714D BDA"),
            ("2:20 PM - 3:10 PM", "AIML"),
            ("3:10 PM - 4:00 PM", "AIML"),
            ("4:00 PM - 5:00 PM", "BCS602 ML Remedial"),
        ],
        "Thursday": [
            ("9:00 AM - 9:55 AM", "BCS701 IOT Lab"),
            ("9:55 AM - 10:50 AM", "BCS702 PC"),
            ("11:05 AM - 12:00 PM", "BAD714D SNA / BCS714D BDA"),
            ("12:00 PM - 12:55 PM", "BIS703 INS / BCS703 CNS"),
            ("1:30 PM - 2:20 PM", "BCS702 PC"),
            ("2:20 PM - 3:10 PM", "AIML"),
            ("3:10 PM - 4:00 PM", "AIML"),
            ("4:00 PM - 5:00 PM", "BCS613A BCT Remedial"),
        ],
    }
}

# -----------------------------------
# LOAD 4TH YEAR TIMETABLE - CORRECTED
# -----------------------------------

if st.button(
    "Load 4th Year A and B Timetables",
    key="load_fourth_year"
):

    added_count = 0
    skipped_count = 0
    conflict_messages = []

    for section, days in fourth_year_timetable.items():

        if section == "A Section":
            assigned_room = room_a
            student_count = strength_a
        else:
            assigned_room = room_b
            student_count = strength_b

        room_details = df[
            df["Room"] == assigned_room
        ].iloc[0]

        for day, periods in days.items():

            for time_slot, subject_name in periods:

                # Check whether the same room is already booked
                already_booked = any(
                    schedule["Day"] == day
                    and schedule["Time"] == time_slot
                    and schedule["Room"] == assigned_room
                    for schedule in st.session_state.timetable
                )

                # Check whether the same timetable entry exists
                already_exists = any(
                    schedule["Year"] == "4th Year Engineering"
                    and schedule["Class"] == "7th Semester " + section
                    and schedule["Day"] == day
                    and schedule["Time"] == time_slot
                    and schedule["Room"] == assigned_room
                    and schedule["Subject"] == subject_name
                    for schedule in st.session_state.timetable
                )

                if already_booked:

                    skipped_count += 1

                    conflict_messages.append(
                        f"{day} | {time_slot} | "
                        f"{assigned_room} | {section}"
                    )

                    continue

                if already_exists:
                    skipped_count += 1
                    continue

                new_schedule = {
                    "Subject": subject_name,
                    "Class": "7th Semester " + section,
                    "Year": "4th Year Engineering",
                    "Students": int(student_count),
                    "Day": day,
                    "Time": time_slot,
                    "Room": assigned_room,
                    "Block": room_details["Block"]
                }

                st.session_state.timetable.append(
                    new_schedule
                )

                added_count += 1

    st.success(
        f"Successfully added {added_count} timetable periods!"
    )

    if skipped_count > 0:

        st.warning(
            f"{skipped_count} periods were skipped "
            "because of existing bookings or duplicate entries."
        )

        for message in conflict_messages:
            st.write("⚠️", message)

# -----------------------------------
# DISPLAY 4TH YEAR TIMETABLE
# -----------------------------------

st.subheader("📋 4th Year Timetable")

all_timetable_df = pd.DataFrame(
    st.session_state.timetable
)


fourth_year_df = all_timetable_df[all_timetable_df["Year"] == "4th Year Engineering"] if not all_timetable_df.empty else all_timetable_df

if not fourth_year_df.empty:
    st.dataframe(fourth_year_df)
else:
    st.warning("No Fourth Year Data Available")

    st.subheader("📋 4th Year Timetable")

    st.dataframe(
        fourth_year_df,
        use_container_width=True,
        hide_index=True
    )
if st.button("Load 3rd Year Timetable", key="load_third_year"):

    room_details = df[df["Room"] == selected_room].iloc[0]

    added_count = 0

    for day, periods in third_year_timetable.items():

        for time_slot, subject_name in periods:

            already_exists = any(
                schedule.get("Year") == "3rd Year Engineering"
                and schedule.get("Day") == day
                and schedule.get("Time") == time_slot
                for schedule in st.session_state.timetable
            )

            if not already_exists:

                new_schedule = {
                    "Subject": subject_name,
                    "Class": "5th Semester CSE-ISE",
                    "Year": "3rd Year Engineering",
                    "Students": int(class_strength),
                    "Day": day,
                    "Time": time_slot,
                    "Room": selected_room,
                    "Block": room_details["Block"]
                }

                st.session_state.timetable.append(new_schedule)

                added_count += 1

    st.success(f"Successfully loaded {added_count} 3rd Year periods!")

    # Display each subject only once per section
    
if st.button("Allocate Classroom", key="allocate_class"):

    if not subject.strip() or not class_name.strip():

        st.error("Please enter Subject and Class Name.")

    else:

        # Find available lecture halls with sufficient capacity
        suitable_rooms = df[
            (df["Status"] == "Available") &
            (df["Capacity"].notna()) &
            (df["Capacity"] >= student_strength)
        ]

        suitable_rooms = suitable_rooms[
            suitable_rooms["Room"].str.contains(
                "LH|Lecture Hall|Seminar Hall",
                case=False,
                regex=True
            )
        ]

        # Check timetable conflicts
        conflict_rooms = []

        for scheduled_class in st.session_state.timetable:

            if (
                scheduled_class["Day"] == day and
                overlaps(scheduled_class["Time"], time_slot)
            ):

                conflict_rooms.append(
                    scheduled_class["Room"]
                )

        # Remove rooms already booked in this time slot
        suitable_rooms = suitable_rooms[
            ~suitable_rooms["Room"].isin(conflict_rooms)
        ]

        if not suitable_rooms.empty:

            best_room = suitable_rooms.sort_values(
                by="Capacity"
            ).iloc[0]

            new_schedule = {"Year": academic_year,
                "Subject": subject,
                "Class": class_name,
                "Year": academic_year,
                "Students": int(student_strength),
                "Day": day,
                "Time": time_slot,
                "Room": best_room["Room"],
                "Block": best_room["Block"]
            }

            st.session_state.timetable.append(
                new_schedule
            )

            st.success("Classroom Allocated Successfully!")

            st.write("🏫 Room:", best_room["Room"])
            st.write("🏢 Block:", best_room["Block"])
            st.write("👥 Capacity:", int(best_room["Capacity"]))
            st.write("📅 Day:", day)
            st.write("⏰ Time:", time_slot)

        else:

            st.error(
                "No suitable classroom available for this time slot. "
                "Try another day, time or student count."
            )

# -----------------------------------
# DISPLAY TIMETABLE
# -----------------------------------

st.subheader("📋 Scheduled Classes")

if st.session_state.timetable:

    timetable_df = pd.DataFrame(
        st.session_state.timetable
    )

    st.dataframe(
        timetable_df,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info("No classes scheduled yet.")

# -----------------------------------
# CLEAR TIMETABLE
# -----------------------------------

if st.button("Clear Timetable", key="clear_tt"):

    st.session_state.timetable = []

    st.success("Timetable Cleared!")

    st.rerun()

# -----------------------------------
# ALL 4 YEARS CLASSROOM AVAILABILITY
# -----------------------------------

st.divider()
st.header("🏫 All 4 Years Classroom Availability")

check_day = st.selectbox(
    "Select Day",
    ["Monday", "Tuesday", "Wednesday",
     "Thursday", "Friday", "Saturday"],
    key="check_day"
)

check_time = st.selectbox(
    "Select Time Slot",
    [
        "9:00 AM - 10:00 AM",
        "10:00 AM - 11:00 AM",
        "11:00 AM - 12:00 PM",
        "12:00 PM - 1:00 PM",
        "2:00 PM - 3:00 PM",
        "3:00 PM - 4:00 PM"
    ],
    key="check_time"
)

occupied_rooms = [
    item["Room"]
    for item in st.session_state.timetable
    if item["Day"] == check_day
    and overlaps(item["Time"], check_time)
]

occupied_rooms = list(set(occupied_rooms))

free_rooms = df[
    ~df["Room"].isin(occupied_rooms)
]

col1, col2, col3 = st.columns(3)

col1.metric("Total Classrooms", len(df))
col2.metric("Occupied Classrooms", len(occupied_rooms))
col3.metric("Free Classrooms", len(free_rooms))

st.subheader("Free Classrooms")

st.dataframe(
    free_rooms[["Room", "Block", "Floor", "Capacity"]],
    use_container_width=True
)

st.subheader("Occupied Classrooms")
st.write(occupied_rooms)

# -----------------------------------
# LIVE CLASSROOM OCCUPANCY MONITOR
# -----------------------------------

# -----------------------------------------
# AUTOMATIC ALL-YEAR CLASSROOM OCCUPANCY
# -----------------------------------------


# -----------------------------------------
# AUTOMATIC CLASSROOM OCCUPANCY CHECKER
# -----------------------------------------

from datetime import datetime
import re

st.divider()
st.header("🏫 Automatic Classroom Occupancy Checker")

st.write(
    "Enter a classroom name or subject code. "
    "The system checks all loaded engineering timetables "
    "using the current day and time."
)

search_query = st.text_input(
    "Enter Classroom Name or Subject Code",
    placeholder="Example: NBL 104 or BCS502",
    key="single_occupancy_search_box"
)

if search_query.strip():

    query = search_query.strip().lower()

    now = datetime.now()
    current_day = now.strftime("%A")
    current_minutes = now.hour * 60 + now.minute

    all_timetable = st.session_state.get("timetable", [])

    def convert_time_to_minutes(time_text):
        time_text = str(time_text).strip().upper()

        for fmt in ["%I:%M %p", "%I %p", "%H:%M"]:
            try:
                parsed = datetime.strptime(time_text, fmt)
                return parsed.hour * 60 + parsed.minute
            except ValueError:
                pass

        return None

    def get_period_range(period_text):
        parts = re.split(
            r"\s*(?:-|TO|–)\s*",
            str(period_text).strip(),
            flags=re.IGNORECASE
        )

        if len(parts) != 2:
            return None, None

        start = convert_time_to_minutes(parts[0])
        end = convert_time_to_minutes(parts[1])

        return start, end

    active_classes = []

    for item in all_timetable:

        day = str(item.get("Day", "")).strip()
        period = str(item.get("Time", "")).strip()

        if day.lower() != current_day.lower():
            continue

        start, end = get_period_range(period)

        if start is not None and end is not None:
            if start <= current_minutes < end:
                active_classes.append(item)

    rooms = df["Room"].dropna().astype(str).tolist()

    matching_rooms = [
        room for room in rooms
        if query == room.lower() or query in room.lower()
    ]

    if matching_rooms:

        selected_room = matching_rooms[0]

        room_classes = [
            item for item in active_classes
            if str(item.get("Room", "")).strip().lower()
            == selected_room.lower()
        ]

        if room_classes:
            st.error("🔴 CLASSROOM IS OCCUPIED")

            for item in room_classes:
                st.write("Classroom:", selected_room)
                st.write("Year:", item.get("Year", "Not specified"))
                st.write("Class:", item.get("Class", "Not specified"))
                st.write("Subject:", item.get("Subject", "Not specified"))
                st.write("Time:", item.get("Time", "Not specified"))

        else:
            st.success("🟢 CLASSROOM IS EMPTY / FREE")
            st.write("Classroom:", selected_room)
            st.write("No class is scheduled in this room right now.")

    else:

        subject_classes = [
            item for item in active_classes
            if query in str(item.get("Subject", "")).lower()
        ]

        if subject_classes:
            st.error("🔴 SUBJECT CLASS IS CURRENTLY IN PROGRESS")

            for item in subject_classes:
                st.write("Classroom:", item.get("Room", "Not specified"))
                st.write("Year:", item.get("Year", "Not specified"))
                st.write("Class:", item.get("Class", "Not specified"))
                st.write("Subject:", item.get("Subject", "Not specified"))
                st.write("Time:", item.get("Time", "Not specified"))

        else:
            st.info("No matching classroom or subject is scheduled right now.")

st.caption(
    "Status is based on the current day, time, and loaded timetables. "
    "It does not physically detect people."
)


# -----------------------------------
# CAMPUS ANALYTICS & UTILIZATION REPORT
# -----------------------------------

st.divider()
st.header("📈 Campus Analytics Dashboard")

# Overall Statistics
total_rooms = len(df)
available_count = len(df[df["Status"] == "Available"])
occupied_count = len(df[df["Status"] == "Occupied"])

utilization = (occupied_count / total_rooms) * 100 if total_rooms > 0 else 0

st.subheader("📊 Overall Campus Statistics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Rooms", total_rooms)
col2.metric("Available Rooms", available_count)
col3.metric("Occupied Rooms", occupied_count)
col4.metric("Occupancy Rate", f"{utilization:.1f}%")

# -----------------------------------
# BLOCK WISE ANALYTICS
# -----------------------------------

st.subheader("🏢 Block-wise Room Utilization")

block_data = df.groupby("Block")["Status"].value_counts().unstack(fill_value=0)

st.bar_chart(block_data)

all_df = pd.DataFrame(st.session_state.timetable)

if not all_df.empty:
    st.dataframe(all_df[all_df["Year"] == "1st Year Engineering"],
                 use_container_width=True, hide_index=True)

# -----------------------------------
# FLOOR WISE ANALYTICS
# -----------------------------------

st.subheader("🏬 Floor-wise Room Distribution")

floor_data = df.groupby("Floor").size()

st.bar_chart(floor_data)

st.dataframe(
    floor_data.rename("Total Rooms"),
    use_container_width=True
)

# -----------------------------------
# AVAILABLE VS OCCUPIED CHART
# -----------------------------------

st.subheader("📌 Available vs Occupied Rooms")

status_data = df["Status"].value_counts()

st.bar_chart(status_data)

# -----------------------------------
# CAPACITY ANALYSIS
# -----------------------------------

st.subheader("👥 Classroom Capacity Analysis")

capacity_data = df[df["Capacity"].notna()]

st.bar_chart(
    capacity_data.set_index("Room")["Capacity"]
)

st.write(
    "This chart displays the capacity of rooms "
    "whose capacity information is available."
)

# -----------------------------------
# REPORT SUMMARY
# -----------------------------------

st.subheader("📝 Campus Utilization Summary")

st.write(f"Total rooms in campus database: {total_rooms}")

st.write(f"Currently occupied rooms: {occupied_count}")

st.write(f"Currently available rooms: {available_count}")

st.write(f"Overall occupancy rate: {utilization:.1f}%")

if utilization > 75:
    st.warning("Campus room occupancy is high.")

elif utilization > 40:
    st.info("Campus room occupancy is moderate.")

else:
    st.success("Campus has good room availability.")

# -----------------------------------
# CAMPUS REPORT DOWNLOAD - EXCEL & PDF
# -----------------------------------

import io
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

st.divider()
st.header("📄 Download Campus Reports")

# -----------------------------------
# EXCEL REPORT
# -----------------------------------

st.subheader("📊 Excel Campus Report")

excel_buffer = io.BytesIO()

with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:

    df.to_excel(
        writer,
        sheet_name="Campus Room Details",
        index=False
    )

    summary_df = pd.DataFrame({
        "Metric": [
            "Total Rooms",
            "Available Rooms",
            "Occupied Rooms",
            "Occupancy Percentage"
        ],
        "Value": [
            len(df),
            len(df[df["Status"] == "Available"]),
            len(df[df["Status"] == "Occupied"]),
            round(
                len(df[df["Status"] == "Occupied"]) / len(df) * 100,
                2
            )
        ]
    })

    summary_df.to_excel(
        writer,
        sheet_name="Campus Summary",
        index=False
    )

st.download_button(
    label="📥 Download Excel Report",
    data=excel_buffer.getvalue(),
    file_name="Campus_AI_Report.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)

# -----------------------------------
# PDF REPORT
# -----------------------------------

st.subheader("📑 PDF Campus Report")

pdf_buffer = io.BytesIO()

pdf = SimpleDocTemplate(
    pdf_buffer,
    pagesize=landscape(A4)
)

styles = getSampleStyleSheet()

content = []

content.append(
    Paragraph(
        "AI-Powered Campus Optimization Report",
        styles["Title"]
    )
)

content.append(Spacer(1, 20))

total_rooms = len(df)

available_count = len(
    df[df["Status"] == "Available"]
)

occupied_count = len(
    df[df["Status"] == "Occupied"]
)

occupancy = (
    occupied_count / total_rooms * 100
    if total_rooms > 0 else 0
)

content.append(
    Paragraph(
        f"Total Rooms: {total_rooms}",
        styles["Normal"]
    )
)

content.append(
    Paragraph(
        f"Available Rooms: {available_count}",
        styles["Normal"]
    )
)

content.append(
    Paragraph(
        f"Occupied Rooms: {occupied_count}",
        styles["Normal"]
    )
)

content.append(
    Paragraph(
        f"Occupancy Rate: {occupancy:.2f}%",
        styles["Normal"]
    )
)

content.append(Spacer(1, 20))

content.append(
    Paragraph(
        "Campus Room Details",
        styles["Heading2"]
    )
)

# Convert room database to PDF table
pdf_data = [
    ["Room", "Capacity", "Block", "Floor", "Status", "Occupied By"]
]

for _, row in df.iterrows():

    pdf_data.append([
        str(row["Room"]),
        str(row["Capacity"]) if pd.notna(row["Capacity"]) else "Unknown",
        str(row["Block"]),
        str(row["Floor"]),
        str(row["Status"]),
        str(row["Occupied By"])
    ])

pdf_table = Table(
    pdf_data,
    repeatRows=1
)

pdf_table.setStyle(
    TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
    ])
)

content.append(pdf_table)

pdf.build(content)

st.download_button(
    label="📥 Download PDF Report",
    data=pdf_buffer.getvalue(),
    file_name="Campus_AI_Report.pdf",
    mime="application/pdf"
)




