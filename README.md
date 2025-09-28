# WhatsApp-Zapier-Reminder-Bot

A Zapier-powered WhatsApp reminder system that automatically sends deadline reminders, weekly check-ins, and daily updates to your WhatsApp group.

## Features

- 🗓️ **Deadline Reminders**: Sends notifications 5 days before deadlines (J-5) and on the due date (J-0)
- 📊 **Weekly Status Updates**: Automatically asks for progress updates every Sunday
- 💬 **Daily Check-ins**: Sends a friendly message when there are no imminent deadlines
- 🔄 **Fully Automated**: Runs daily at a scheduled time with no manual intervention needed
- 🌐 **WhatsApp Group Integration**: Messages are sent directly to your WhatsApp group

## How It Works

This system uses Zapier to:
1. Run a scheduled check of project deadlines every day
2. Generate appropriate reminder messages based on deadline proximity
3. Send messages to your WhatsApp group via the WhatsApp Business API

## Setup Instructions

See the [setup guide](setup_guide.md) for step-by-step instructions on how to implement this in your own Zapier account.

## Example Usage

This bot sends three types of messages:

### 1. J-5 Reminder (5 days before deadline)
```
Bonjour c'est le bot WhatsApp, Project Kickoff Meeting à rendre dans 5 jours. 
👤 *Responsable(s) :* Team Lead
```

### 2. J-0 Reminder (on the deadline day)
```
Bonjour c'est le bot WhatsApp, Project Kickoff Meeting à rendre aujourd'hui. 
👤 *Responsable(s) :* Team Lead
```

### 3. Sunday Status Update
```
Bonjour c'est le bot WhatsApp, pouvez vous résumer sur quoi vous avez pu avancer cette semaine pour que toute l'équipe soit à jour?
```

### 4. Default Daily Message (when no deadlines are imminent)
```
Bonjour tout le monde c'est le bot WhatsApp, pas de deadline à l'horizon, happy coding & marketing!
```

## Customization

You can easily customize:
- The deadline data in the Python code
- Message formats and wording
- The schedule for when messages are sent
- The criteria for when reminders are triggered





