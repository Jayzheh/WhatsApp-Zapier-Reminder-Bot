# Setup Guide

Follow these steps to implement the WhatsApp Reminder Bot in your Zapier account:

## Prerequisites

- A Zapier account
- Access to WhatsApp Business API (through SyncMate or similar integration)
- Your project deadlines list

## Step-by-Step Instructions

### 1. Create a New Zap

1. Log in to your Zapier account
2. Click "Create Zap"

### 2. Set Up the Trigger

1. Select "Schedule by Zapier" as your trigger app
2. Choose "Every Day" as the event
3. Set the time to 9:00 AM (or your preferred time)
4. Test the trigger

### 3. Add the Code Step

1. Add a new step and select "Code by Zapier"
2. Choose "Run Python"
3. Copy the code from the `code.py` file
4. Replace the example deadlines with your own project deadlines
5. Test the step to ensure it outputs the expected data

### 4. Add a Filter Step

1. Add a new step and select "Filter by Zapier"
2. Set the condition: "Only continue if..."
3. Choose "Has Messages" from the Code step output
4. Set it to "is true"
5. Test the filter

### 5. Set Up the WhatsApp Integration

1. Add a new step and select "WhatsApp Notifications" (or your preferred WhatsApp integration)
2. Choose "Send Message" as the action
3. Connect your WhatsApp Business account
4. For the recipient, enter your WhatsApp group ID
5. For the message content, select "Message Text" from the Code step output
6. Test the WhatsApp step

### 6. Review and Publish

1. Review all steps to ensure they are configured correctly
2. Click "Publish" to activate your Zap

## Troubleshooting

If your Zap isn't working as expected:

1. **Check the Code Step Output**: Ensure it's producing the expected messages
2. **Verify the Filter Condition**: Make sure it's only allowing messages when appropriate
3. **Test WhatsApp Connectivity**: Confirm your WhatsApp integration is working properly

## Maintenance

To update your deadlines:

1. Edit your Zap
2. Go to the Code step
3. Modify the deadlines list
4. Save and republish your Zap

