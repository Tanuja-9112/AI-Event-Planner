
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


# AGENT 1: MASTERMIND

def mastermind_agent(event, date, budget, guests):

    event_name = event.lower()

    if "college" in event_name or "fest" in event_name:
        tasks = [
            "Book college auditorium or ground",
            "Arrange cultural activities",
            "Invite chief guests",
            "Organize student competitions",
            "Arrange food and refreshments",
            "Manage student registration",
            "Arrange sound and lighting"
        ]

    elif "birthday" in event_name:
        tasks = [
            "Select and decorate the venue",
            "Arrange birthday cake",
            "Prepare guest invitations",
            "Arrange food and refreshments",
            "Plan birthday games",
            "Organize photography"
        ]

    elif "wedding" in event_name:
        tasks = [
            "Book wedding venue",
            "Arrange catering",
            "Plan decorations",
            "Coordinate guest invitations",
            "Arrange music and photography",
            "Prepare wedding schedule"
        ]

    else:
        tasks = [
            "Book event venue",
            "Prepare guest invitations",
            "Arrange food and refreshments",
            "Plan decorations",
            "Arrange sound and lighting",
            "Prepare event schedule"
        ]

    return tasks


# AGENT 2: WORKHORSE

def workhorse_agent(event, date, budget, guests, tasks):

    budget_split = {
        "Venue": budget * 0.20,
        "Food": budget * 0.30,
        "Decoration": budget * 0.15,
        "Sound and Lighting": budget * 0.15,
        "Marketing": budget * 0.10,
        "Miscellaneous": budget * 0.10
    }

    event_name = event.lower()

    if "birthday" in event_name:
        schedule = [
            {"time": "05:00 PM", "activity": "Guest Arrival"},
            {"time": "05:30 PM", "activity": "Cake Cutting"},
            {"time": "06:00 PM", "activity": "Games and Activities"},
            {"time": "07:00 PM", "activity": "Dinner"},
            {"time": "08:00 PM", "activity": "Photography"}
        ]

    elif "wedding" in event_name:
        schedule = [
            {"time": "09:00 AM", "activity": "Guest Arrival"},
            {"time": "10:00 AM", "activity": "Wedding Ceremony"},
            {"time": "12:00 PM", "activity": "Lunch"},
            {"time": "02:00 PM", "activity": "Photography"},
            {"time": "04:00 PM", "activity": "Closing"}
        ]

    else:
        schedule = [
            {"time": "09:00 AM", "activity": "Guest Registration"},
            {"time": "10:00 AM", "activity": "Inauguration"},
            {"time": "11:00 AM", "activity": "Cultural Activities"},
            {"time": "01:00 PM", "activity": "Lunch"},
            {"time": "02:00 PM", "activity": "Competitions"},
            {"time": "04:00 PM", "activity": "Prize Distribution"},
            {"time": "05:00 PM", "activity": "Closing Ceremony"}
        ]

    checklist = [
        "Book the venue",
        "Confirm food arrangements",
        "Complete decorations",
        "Test sound and lighting",
        "Prepare guest list",
        "Arrange registration desk",
        "Prepare certificates and prizes"
    ]

    return {
        "budget_split": budget_split,
        "schedule": schedule,
        "checklist": checklist
    }



# AGENT 3: DEVIL'S ADVOCATE

def devils_advocate_agent(plan, budget):

    issues = []

    # Check total budget
    total = sum(plan["budget_split"].values())

    if round(total, 2) != round(budget, 2):
        issues.append("Budget allocation does not match total budget.")

    # Check schedule
    if not plan["schedule"]:
        issues.append("Event schedule is missing.")

    times = [item["time"] for item in plan["schedule"]]

    if len(times) != len(set(times)):
        issues.append("Duplicate schedule timings found.")

    # Check checklist
    if len(plan["checklist"]) < 5:
        issues.append("Event checklist needs more tasks.")

    # Final review
    if issues:
        status = "Needs Improvement"
    else:
        status = "Approved"

    return {
        "agent": "Devil's Advocate",
        "status": status,
        "issues": issues,
        "budget_checked": True,
        "schedule_checked": True
    }


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():

    try:
        data = request.get_json()

        event = data.get("event")
        date = data.get("date")
        budget = float(data.get("budget"))
        guests = int(data.get("guests"))

        if not event or not date or budget <= 0 or guests <= 0:
            return jsonify({"error": "Invalid event details"}), 400

        # Agent 1
        tasks = mastermind_agent(event, date, budget, guests)

        # Agent 2
        plan = workhorse_agent(
            event, date, budget, guests, tasks
        )

        # Agent 3
        review = devils_advocate_agent(plan, budget)

        return jsonify({
            "message": "All three agents completed successfully!",
            "mastermind": tasks,
            "workhorse": plan,
            "devils_advocate": review
        })

    except (ValueError, TypeError):
        return jsonify({"error": "Please enter valid event details"}), 400


if __name__ == "__main__":
    app.run(debug=True)
