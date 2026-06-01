from flask import Flask, render_template, request, redirect, session
import mysql.connector
from datetime import date, datetime
from mysql.connector import IntegrityError

app = Flask(__name__)
app.secret_key = "supersecretkey123"

# ---------------- DB CONNECTION ----------------
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="deepika@system2025",
        database="healthcare",
        buffered=True
    )

# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("user/login.html")

# ---------------- ADMIN LOGIN ----------------
@app.route("/adminlogin", methods=["GET","POST"])
def adminlogin():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_db_connection()
        cur = conn.cursor(dictionary=True)

        cur.execute("SELECT * FROM admin WHERE username=%s AND password=%s",
                    (username, password))

        admin = cur.fetchone()

        cur.close()
        conn.close()

        if admin:
            session["admin_logged_in"] = True
            return redirect("/admindashboard")
        else:
            return "Invalid Login"

    return render_template("admin/adminlogin.html")


#---------------- ADMIN DASHBOARD ----------------

@app.route('/admindashboard')
def admindashboard():
    
    if "admin_logged_in" not in session:  # protect page
        return redirect("/adminlogin")
    
    return render_template("admin/admindashboard.html")

# ----------------ADMIN VIEW USERS ----------------
@app.route("/admin/view_users")
def view_users():

    if "admin_logged_in" not in session:
        return redirect("/adminlogin")

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM user")
    users = cur.fetchall()

    cur.close()
    conn.close()

    return render_template("admin/viewusers.html", users=users)

# ---------------- ADMIN VIEW APPOINTMENTS ----------------#
@app.route("/admin/view_appointments")
def view_appointments():
    if "admin_logged_in" not in session:
        return redirect("/adminlogin")
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(""" SELECT a.id, u.name, d.name, a.appointment_date, a.appointment_time, a.status FROM appointment a JOIN user u ON a.user_phone = u.phone JOIN doctor d ON a.doctor_id = d.id ORDER BY a.appointment_date ASC """)
    appointments = cur.fetchall()
    cur.close()
    conn.close()
    return render_template("admin/viewappointments.html", appointments=appointments)
# ---------------- SHOW DOCTORS ----------------
@app.route('/admin/show_doctors')
def show_doctor():
    if "admin_logged_in" not in session:
        return redirect("/adminlogin")

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM doctor")
    doctors = cur.fetchall()
    cur.close(); conn.close()

    return render_template("admin/showdoctor.html", doctors=doctors)

# ---------------- ADD DOCTOR ----------------
@app.route("/admin/add_doctors", methods=["GET","POST"])
def add_doctors():

    if "admin_logged_in" not in session:
        return redirect("/adminlogin")

    if request.method == "POST":
        id = request.form["id"]
        name = request.form["name"]
        speciality = request.form["speciality"]
        experience = request.form["experience"]
        password = request.form["password"]

        con = get_db_connection()
        cursor = con.cursor()

        cursor.execute("""
        INSERT INTO doctor (id,name,speciality,experience,password)
        VALUES (%s,%s,%s,%s,%s)
        """,(id,name,speciality,experience,password))
        
        con.commit()
        cursor.close()
        con.close()

        return redirect("/admin/show_doctors")

    return render_template("admin/adddoctors.html")

# ---------------- DELETE DOCTOR ----------------
@app.route("/deletedoc/<int:id>")
def delete_doctor(id):
    
    if "admin_logged_in" not in session:
        return redirect("/adminlogin")

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM appointment WHERE doctor_id=%s", (id,))
    cur.execute("DELETE FROM doctor WHERE id=%s", (id,))

    conn.commit()
    cur.close()
    conn.close()

    return redirect("/admin/show_doctors")

# ---------------- EDIT DOCTOR ----------------
@app.route("/editdoc/<int:id>", methods=["GET","POST"], endpoint="edit_doctor")
def edit_doctor(id):
    
    if "admin_logged_in" not in session:
        return redirect("/adminlogin")

    conn = get_db_connection()
    cur = conn.cursor()

    # When admin clicks UPDATE button → open form with old data
    if request.method == "GET":
        cur.execute("SELECT * FROM doctor WHERE id=%s", (id,))
        doctor = cur.fetchone()
        cur.close(); conn.close()
        return render_template("admin/editdoctor.html", doctor=doctor)

                # When admin submits updated form
    name = request.form["name"]
    speciality = request.form["speciality"]
    experience = request.form["experience"]
    password = request.form["password"]

    cur.execute("""
        UPDATE doctor
        SET name=%s, speciality=%s, experience=%s, password=%s 
        WHERE id=%s
    """,(name,speciality,experience,password,id))

    conn.commit()
    cur.close(); conn.close()

    return redirect("/admin/show_doctors")

#--------------- DOCTOR LOGIN --------------#

@app.route("/doctorlogin", methods=["GET","POST"])
def doctor_login():
    if request.method == "POST":
        doc_id = request.form["doctor_id"]
        password = request.form["password"]

        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT id,name FROM doctor WHERE id=%s AND password=%s",
                    (doc_id,password))
        doctor = cur.fetchone()
        cur.close(); conn.close()

        if doctor:
            session["doctor"] = doctor[0]
            session["doctor_name"] = doctor[1]
            return redirect("/doctor/home")
        else:
            return render_template("doctor/doctorlogin.html", msg="Invalid Credentials")

    return render_template("doctor/doctorlogin.html")

# ------------- DOCTOR HOME PAGE -----------#
@app.route("/doctor/home")
def doctor_home():

    if "doctor" not in session:
        return redirect("/doctorlogin")

    return render_template("doctor/doctorhome.html")

#------------- DOCTOR DASHBOARD -------------#

@app.route("/doctor/dashboard")
def doctor_dashboard():

    if "doctor" not in session:
        return redirect("/doctorlogin")

    doc_id = session["doctor"]

    conn = get_db_connection()
    cur = conn.cursor()
    # Appointment list
    cur.execute("""
        SELECT
            a.id,
            u.id,
            u.name,
            u.phone,
            a.appointment_date,
            a.appointment_time,
            a.queue_number,
            a.status
        FROM appointment a
        JOIN user u ON a.user_phone = u.phone
        WHERE a.doctor_id=%s
        ORDER BY a.appointment_date, a.appointment_time, a.queue_number
    """,(doc_id,))

    appointments = cur.fetchall()

    cur.close()
    conn.close()

    return render_template(
        "doctor/doctordashboard.html",
        appointments=appointments,
    )

# ---------------- SHOW DISEASE ----------------
@app.route('/admin/show_disease')
def show_disease():
    if "admin_logged_in" not in session:
        return redirect("/adminlogin")

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM disease")
    data = cur.fetchall()
    cur.close()
    conn.close()

    return render_template("admin/showdisease.html", disease=data)

# ---------------- ADD DISEASE ----------------
@app.route('/admin/add_disease', methods=["GET","POST"])
def add_disease():
    if "admin_logged_in" not in session:
        return redirect("/adminlogin")

    if request.method == "POST":
        name = request.form['name']
        symptom = request.form['symptom']
        specialist = request.form['specialist']

        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO disease(name,symptom,specialist) VALUES (%s,%s,%s)",
            (name, symptom, specialist)
        )
        conn.commit()
        cur.close()
        conn.close()

        return redirect("/admin/show_disease")

    return render_template("admin/adddisease.html")

# ---------------- DELETE DISEASE ----------------
@app.route("/deletedis/<int:id>")
def delete_disease(id):
    if "admin_logged_in" not in session:
        return redirect("/adminlogin")

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM disease WHERE id=%s", (id,))
    conn.commit()
    cur.close()
    conn.close()

    return redirect("/admin/show_disease")

# ---------------- EDIT DISEASE ----------------
@app.route("/editdis/<int:id>", methods=["GET","POST"])
def edit_disease(id):
    if "admin_logged_in" not in session:
        return redirect("/adminlogin")

    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == "GET":            #Open Edit form with old data
        cur.execute("SELECT * FROM disease WHERE id=%s",(id,))
        disease = cur.fetchone()
        cur.close(); conn.close()
        return render_template("admin/editdisease.html", disease=disease)

    name = request.form["name"]            #Update data
    symptom = request.form["symptom"]
    specialist = request.form["specialist"]

    cur.execute("""
        UPDATE disease
        SET name=%s, symptom=%s, specialist=%s
        WHERE id=%s
    """,(name,symptom,specialist,id))

    conn.commit()
    cur.close(); conn.close()

    return redirect("/admin/show_disease")

# ---------------- DISEASE PAGE ----------------
@app.route("/disease", methods=["GET","POST"])
def disease():
    if "phone" not in session:
        return redirect("/login")

    conn = get_db_connection()
    cur = conn.cursor()

    # get specialities for dropdown
    cur.execute("SELECT DISTINCT speciality FROM doctor")
    specialities = [row[0] for row in cur.fetchall()]

    selected = request.form.get("speciality") if request.method == "POST" else ""

    # filter doctors
    if selected:
        cur.execute(
            "SELECT id,name,speciality,experience FROM doctor WHERE speciality=%s",
            (selected,)
        )
    else:
        cur.execute("SELECT id,name,speciality,experience FROM doctor")

    doctors = cur.fetchall()
    cur.close()
    conn.close()

    return render_template(
        "user/disease.html",
        specialities=specialities,
        doctors=doctors,
        selected=selected
    )
#---------------USER REGISTER--------------#

@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        phone = request.form['phone']

        conn = get_db_connection()
        cur = conn.cursor()

        # Check if phone already exists
        cur.execute("SELECT * FROM user WHERE phone=%s",(phone,))
        existing = cur.fetchone()

        if existing:
            cur.close()
            conn.close()
            return "Phone number already registered"

        # Insert new user
        cur.execute(
            "INSERT INTO user(name,email,password,phone) VALUES(%s,%s,%s,%s)",
            (name,email,password,phone)
        )

        conn.commit()
        cur.close()
        conn.close()

        return redirect("/login")

    return render_template("user/register.html")

#-----------------USER LOGIN---------------#
@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        login_value = request.form["login"]
        pwd = request.form["password"]

        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT name, phone FROM user
            WHERE (email=%s OR phone=%s) AND password=%s
        """, (login_value, login_value, pwd))

        user = cur.fetchone()
        cur.close()
        conn.close()

        if user:
            session["phone"] = user[1]
            session["name"] = user[0]
            return redirect("/user/dashboard")
        else:
            return render_template("user/login.html", msg="Invalid credentials")

    return render_template("user/login.html")

# --------------- USER DASHBOARD ----------------

@app.route("/user/dashboard")
def user_dashboard():
    if "phone" not in session:
        return redirect("/login")

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM disease")
    disease = cur.fetchall()
    cur.close(); conn.close()

    return render_template("user/haha.html", disease=disease)

# --------------- USER BOOK APPOINTMENT -----------------
@app.route("/doctor/<int:id>", methods=["GET","POST"])
def book_doctor(id):

    if "phone" not in session:
        return redirect("/login")

    uphone = session["phone"]
    ALL_TIMES = ["10:00 AM","11:00 AM","12:00 PM","02:00 PM","03:00 PM"]

    conn = get_db_connection()
    cur = conn.cursor()
    error = None

    selected_date = request.form.get("date") or request.args.get("date")

    if not selected_date:
            selected_date = date.today().strftime("%Y-%m-%d")

    # ---------- BOOK SLOT ----------
    if request.method == "POST":

        selected_time = request.form["time"]

        #Past date check
        selected_date_obj = datetime.strptime(selected_date, "%Y-%m-%d").date()

        if selected_date_obj < date.today():
            error = "You cannot book past dates"

        else:
            #Duplicate check
            cur.execute("""
                SELECT id FROM appointment
                WHERE doctor_id=%s
                AND appointment_date=%s
                AND appointment_time=%s
                AND user_phone=%s
                AND status!='Cancelled'
            """,(id,selected_date,selected_time,uphone))

            already_booked = cur.fetchone()

            if already_booked:
                error = "You already booked this slot"

            else:
                # Slot check
                cur.execute("""
                    SELECT id FROM appointment
                    WHERE doctor_id=%s
                    AND appointment_date=%s
                    AND appointment_time=%s
                    AND status!='Cancelled'
                """,(id,selected_date,selected_time))

                slot_taken = cur.fetchone()

                if slot_taken:
                    error = "Doctor is not available at this time"

                else:
                    # Get queue number
                    cur.execute("""
                    SELECT COUNT(*) FROM appointment
                    WHERE doctor_id=%s
                    AND appointment_date=%s
                    AND appointment_time=%s
                    AND status!='Cancelled'
                    """,(id,selected_date,selected_time))

                    queue = cur.fetchone()[0] + 1

                    # Insert booking
                    cur.execute("""
                    INSERT INTO appointment
                    (doctor_id,user_phone,appointment_date,appointment_time,queue_number,status)
                    VALUES (%s,%s,%s,%s,%s,'Booked')
                    """,(id,uphone,selected_date,selected_time,queue))

                    conn.commit()
                    cur.close()
                    conn.close()
                    return redirect("/success")

    # ---------- GET BOOKED TIMES ----------
    cur.execute("""
        SELECT appointment_time FROM appointment
        WHERE doctor_id=%s
        AND appointment_date=%s
        AND status!='Cancelled'
    """,(id,selected_date))

    booked = [r[0] for r in cur.fetchall()]

    cur.close()
    conn.close()

    return render_template(
        "user/book.html",
        times=ALL_TIMES,
        booked_times=booked,
        selected_date=selected_date,
        error=error
    )

#----------------UPDATE APPOINTMENT STATUS --------------#
@app.route("/update_status/<int:aid>/<string:new_status>")
def update_status(aid, new_status):

    if "doctor" not in session:
        return redirect("/doctorlogin")

    conn = get_db_connection()
    cur = conn.cursor()

    # Get current status
    cur.execute("SELECT status, doctor_id, appointment_date, appointment_time FROM appointment WHERE id=%s", (aid,))
    data = cur.fetchone()

    if not data:
        cur.close(); conn.close()
        return redirect("/doctor/dashboard")

    current_status, doc_id, app_date, app_time = data

    # VALID STATUS FLOW
    valid_flow = {
        "Booked": ["Confirmed"],
        "Confirmed": ["Consultation"],
        "Consultation": ["Completed"],
        "Completed": [],
        "Cancelled": []
    }

    # Check if transition allowed
    if new_status in valid_flow.get(current_status, []):
        cur.execute("UPDATE appointment SET status=%s WHERE id=%s", (new_status, aid))
        conn.commit()

    # Reorder only if cancelled
    if new_status == "Cancelled":
        cur.execute("""
            SELECT id FROM appointment
            WHERE doctor_id=%s AND appointment_date=%s
            AND appointment_time=%s AND status!='Cancelled'
            ORDER BY queue_number
        """,(doc_id,app_date,app_time))

        remaining = cur.fetchall()

        q = 1
        for r in remaining:
            cur.execute("UPDATE appointment SET queue_number=%s WHERE id=%s",(q,r[0]))
            q += 1

        conn.commit()

    cur.close()
    conn.close()

    return redirect("/doctor/dashboard")

#----------------- USER MY APPOINTMENTS -----------------#
@app.route("/my_appointments")
def my_appointments():

    if "phone" not in session:
        return redirect("/login")

    uphone = session["phone"]

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
    SELECT a.id,d.name,a.appointment_date,a.appointment_time,a.queue_number,a.status
    FROM appointment a
    JOIN doctor d ON a.doctor_id = d.id
    WHERE a.user_phone=%s
    ORDER BY a.appointment_date DESC
""",(uphone,))


    data = cur.fetchall()

    cur.close()
    conn.close()

    return render_template("user/myappointments.html", data=data)
#--------------CHECK APPOINTMENT STATUS (AJAX)-----------------#
from flask import jsonify

@app.route('/check_status/<int:appt_id>')
def check_status(appt_id):

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT status FROM appointment WHERE id=%s", (appt_id,))
    status = cur.fetchone()

    cur.close()
    conn.close()

    if status:
        return jsonify({"status": status[0]})
    else:
        return jsonify({"status": None})

#----------------CANCEL APPOINTMENT BY USER-----------------#
@app.route("/cancel/<int:aid>", methods=["POST"])
def cancel_appointment(aid):

    if "phone" not in session:
        return redirect("/login")

    uphone = session["phone"]

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT doctor_id, appointment_date, appointment_time
        FROM appointment WHERE id=%s AND user_phone=%s
    """,(aid,uphone))

    data = cur.fetchone()
    if not data:
        cur.close()
        conn.close()
        return redirect("/my_appointments")

    doc_id, app_date, app_time = data


    cur.execute("UPDATE appointment SET status='Cancelled' WHERE id=%s",(aid,))
    conn.commit()

    # reorder queue
    cur.execute("""
        SELECT id FROM appointment
        WHERE doctor_id=%s AND appointment_date=%s
        AND appointment_time=%s AND status!='Cancelled'
        ORDER BY queue_number
    """,(doc_id,app_date,app_time))

    remaining = cur.fetchall()

    q = 1
    for r in remaining:
        cur.execute("UPDATE appointment SET queue_number=%s WHERE id=%s",(q,r[0]))
        q += 1

    conn.commit()
    cur.close(); conn.close()

    return redirect("/my_appointments")

#---------------- SUCCESS & LOGOUT -----------------#


@app.route("/success")
def success():
    return render_template("user/success.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

@app.route("/test")
def test():
    return "Flask working!"

#-------------------- RUN APP ----------------#
print(app.url_map)
if __name__ == "__main__":
    app.run(debug=True)
