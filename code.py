import datetime
import json

# Load deadlines from a separate file
# In Zapier, you would paste your deadlines directly in the code
# But for GitHub, we'll show how to load from a file
# Replace this with your deadlines in Zapier
try:
    # This won't work in Zapier but is good for the GitHub example
    with open('deadlines.json', 'r') as file:
        deadlines_raw = json.load(file)
except:
    # Example deadlines (replace with your own in Zapier)
    deadlines_raw = [
        {"name": "Project Kickoff Meeting", "responsible": "Team Lead", "date_str": "01/10/2025"},
        {"name": "Requirements Documentation", "responsible": "Product Manager", "date_str": "15/10/2025"},
        {"name": "UI/UX Design Mockups", "responsible": "Design Team", "date_str": "30/10/2025"},
        {"name": "Database Schema Design", "responsible": "Backend Team", "date_str": "15/11/2025"},
        {"name": "API Development", "responsible": "Backend Team", "date_str": "01/12/2025"},
        {"name": "Frontend Development", "responsible": "Frontend Team", "date_str": "15/12/2025"},
        {"name": "Integration Testing", "responsible": "QA Team", "date_str": "10/01/2026"},
        {"name": "User Acceptance Testing", "responsible": "Product Team", "date_str": "25/01/2026"},
        {"name": "Production Deployment", "responsible": "DevOps Team", "date_str": "01/02/2026"},
        {"name": "Post-Launch Review", "responsible": "All Teams", "date_str": "15/02/2026"},
    ]

# Process the deadlines
deadlines = []
for item in deadlines_raw:
    try:
        day, month, year = map(int, item['date_str'].split('/'))
        deadlines.append({
            "name": item['name'],
            "responsible": item['responsible'],
            "date": datetime.date(year, month, day),
            "date_str": item['date_str']
        })
    except ValueError:
        print(f"Error parsing date for task {item['name']}. Skipping.")

# Check for deadlines
today = datetime.date.today()
messages = []
has_deadline_reminders = False

# First check if it's Sunday - if so, add the weekly status update message
if today.weekday() == 6:  # 6 is Sunday (0 is Monday, 1 is Tuesday, etc.)
    sunday_message = (
        "Bonjour c'est le bot WhatsApp, pouvez vous résumer sur quoi vous avez pu avancer "
        "cette semaine pour que toute l'équipe soit à jour?"
    )
    messages.append(sunday_message)

# Then check deadlines
for item in deadlines:
    due_date = item['date']
    project_name = item['name']
    responsible = item['responsible']
    due_date_str = item['date_str']
    
    time_until = due_date - today
    days_until = time_until.days
    
    # J-0: Reminder for today's deadline
    if days_until == 0:
        message = (
            f"Bonjour c'est le bot WhatsApp, {project_name} à rendre aujourd'hui. "
            f"👤 *Responsable(s) :* {responsible}"
        )
        messages.append(message)
        has_deadline_reminders = True
        
    # J-5: Preventive reminder 5 days before
    elif days_until == 5:
        message = (
            f"Bonjour c'est le bot WhatsApp, {project_name} à rendre dans 5 jours. "
            f"👤 *Responsable(s) :* {responsible}"
        )
        messages.append(message)
        has_deadline_reminders = True

# If it's not Sunday and there are no deadline reminders, add the default message
if not has_deadline_reminders and today.weekday() != 6:
    default_message = "Bonjour tout le monde c'est le bot WhatsApp, pas de deadline à l'horizon, happy coding & marketing!"
    messages.append(default_message)

# Combine all messages into one string
combined_message = "\n\n--- 📋 MESSAGE SUIVANT ---\n\n".join(messages) if messages else ""

output = {
    'message_text': combined_message,
    'has_messages': len(messages) > 0,
    'message_count': len(messages),
    'debug_today': today.strftime('%Y-%m-%d')
}

# For GitHub documentation - this won't execute in Zapier
if __name__ == "__main__":
    print("Today's date:", today)
    print("Messages to send:", messages)
    print("Output:", output)

