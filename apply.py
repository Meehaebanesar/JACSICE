from flask import Flask, render_template, request, jsonify
import pandas as pd
import os

app = Flask(__name__)

# 🧠 Memory
context = {
    "intent": None,
    "fee_type": None
}

@app.route("/")
def home():
    return render_template("add.html")

@app.route("/chat", methods=["POST"])
def chat():
    global context

    data = request.get_json()
    user_msg = data.get("message", "").lower().strip()

    # 🔥 Load CSV
    file_path = os.path.join(os.getcwd(), "college_courses_fees.csv")
    df = pd.read_csv(file_path)

    # 👋 Greeting
    if user_msg in ["hi", "hello", "hey"]:
        return jsonify(reply="Hi 😊 Ask about fees, scholarship, seats or college details.")

    # 🏫 College info (IMAGE)
    if "college" in user_msg or "about" in user_msg:
        return jsonify(reply={
            "text": "🏫 Our College Campus 🏟️\nBig ground 🏟️, Canteen 🍽️, 14 buses 🚌, 140+ staff 👨‍🏫👩‍🏫, NBA accreditation 🏅, Chapel ⛪",
            "image": "https://www.jacsicoe.in/images/home_slider/slider%20sm.jpg"
        })

    # 🎓 Scholarship
    if "scholarship" in user_msg or "scholar" in user_msg:
        return jsonify(reply=(
            "🎓 Scholarship Details:\n"
            "👉 First Graduate scholarship\n"
            "👉 BC / MBC scholarship\n"
            "👉 PMSS scholarship\n"
            "👉 Government schemes available"
        ))

    # 👨‍🎓 Seats
    if "seat" in user_msg or "admission" in user_msg:
        return jsonify(reply=(
            "🧑‍🎓 Seats Info:\n"
            "👉 Total: 60\n"
            "👉 Counseling: 50\n"
            "👉 Management: 10"
        ))

    # 💡 Sections
    if "section" in user_msg:
        return jsonify(reply="💡 CSE la 2 sections iruku.")

    # 🔍 Fee type detect
    if "exam" in user_msg:
        context["intent"] = "fees"
        context["fee_type"] = "exam"
        return jsonify(reply="Which course exam fees you want?")

    if "bus" in user_msg:
        context["intent"] = "fees"
        context["fee_type"] = "bus"
        return jsonify(reply="Which course bus fees you want?")

    if "tuition" in user_msg:
        context["intent"] = "fees"
        context["fee_type"] = "tuition"
        return jsonify(reply="Which course tuition fees you want?")

    if "hostel" in user_msg:
        context["intent"] = "fees"
        context["fee_type"] = "hostel"
        return jsonify(reply="Which course hostel fees you want?")

    # 💰 Course match
    for _, row in df.iterrows():
        course = row["course"].lower()

        if course in user_msg or any(word in course for word in user_msg.split()):

            # 🧠 Context memory
            if context["intent"] == "fees":

                if context["fee_type"] == "exam":
                    context = {"intent": None, "fee_type": None}
                    return jsonify(reply=f"{row['course']} Exam Fees = ₹{row['exam_fees']}")

                if context["fee_type"] == "bus":
                    context = {"intent": None, "fee_type": None}
                    return jsonify(reply=f"{row['course']} Bus Fees = ₹{row['bus_fees']}")

                if context["fee_type"] == "tuition":
                    context = {"intent": None, "fee_type": None}
                    return jsonify(reply=f"{row['course']} Tuition Fees = ₹{row['tuition_fees']}")

                if context["fee_type"] == "hostel":
                    context = {"intent": None, "fee_type": None}
                    return jsonify(reply=f"{row['course']} Hostel Fees = ₹{row['hostel_fees']}")

            # 👉 Direct question
            if "exam" in user_msg:
                return jsonify(reply=f"{row['course']} Exam Fees = ₹{row['exam_fees']}")

            if "bus" in user_msg:
                return jsonify(reply=f"{row['course']} Bus Fees = ₹{row['bus_fees']}")

            if "tuition" in user_msg:
                return jsonify(reply=f"{row['course']} Tuition Fees = ₹{row['tuition_fees']}")

            if "hostel" in user_msg:
                return jsonify(reply=f"{row['course']} Hostel Fees = ₹{row['hostel_fees']}")

            return jsonify(reply=f"{row['course']} Total Fees = ₹{row['total_fees']}")

    # 📚 Programmes Offered
    if "programmes" in user_msg or "courses offered" in user_msg:
        return jsonify(reply=(
            "🎓 Programmes Offered:\n"
            "B.E - Electronics and Communication Engineering (60 seats)\n"
            "B.E - Computer Science and Engineering (120 seats)\n"
            "B.Tech - Information Technology (60 seats)\n"
            "B.E - Mechanical Engineering (60 seats)\n"
            "B.Tech - Artificial Intelligence and Data Science (60 seats)\n"
            "M.E - Computer Science and Engineering (18 seats)\n"
            "M.E - Electronics and Communication Engineering (18 seats)\n"
            "M.Tech - Information Technology (18 seats)\n"
            "MBA - Master of Business Administration"
        ))

    # 📞 Contact
    if "contact" in user_msg:
        return jsonify(reply=(
            "📞 Admission Contact:\n"
            "College Office - 04639 279906\n"
            "Principal Office - 04639 278513\n"
            "Correspondent - 94431 62600\n"
            "Principal - 94422 42889\n"
            "Admission - 94868 66497"
        ))

    # 📝 Application
    if "application" in user_msg or "apply" in user_msg:
        return jsonify(reply=(
            "📝 Application Form:\n"
            "You can get the application form in our office.\n"
            "Mon - Fri : 10 AM to 5 PM\n"
            "Saturday : 10 AM to 4:30 PM\n\n"
            "Required documents:\n"
            "- Mark sheets\n"
            "- Transfer Certificate\n"
            "- Community Certificate"
        ))

    # 💡 General fees
    if "fee" in user_msg:
        context["intent"] = "fees"
        context["fee_type"] = None
        return jsonify(reply="Which course fees you want? (CSE / ME CSE / ECE / ME ECE / IT / M.Tech IT / AI / MECH / MBA)")

    return jsonify(reply="Try like 'CSE exam fees', 'course details', 'scholarship', 'seats info'")

if __name__ == "__main__":
    app.run(debug=True)