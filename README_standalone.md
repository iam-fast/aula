# Aula API Client

A standalone Python client for interacting with the [aula.dk](https://www.aula.dk) API. This client provides access to school information, schedules, messages, and more for Danish schools using the Aula platform.

## Features

- **Authentication**: Handles UniLogin authentication flow
- **School Schedules**: Retrieve school calendars and events
- **Weekly Plans**: Get weekly plans from various providers (Min Uddannelse, Meebook, EasyIQ, Systematic)
- **Homework Assignments**: Access homework from Min Uddannelse
- **Messages**: Check for unread messages and retrieve message content
- **Reminder Lists**: Get reminder lists from Systematic
- **Custom API Calls**: Make direct API calls to Aula endpoints
- **Token Management**: Automatic token handling for widget authentication

## Installation

1. Clone or download this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Environment Setup

### Option 1: Interactive Setup (Recommended)

Run the interactive setup script:

```bash
python setup_env.py
```

This will guide you through creating a `.env` file with your credentials.

### Option 2: Manual Setup

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and add your Aula credentials:
   ```bash
   AULA_USERNAME=your_email@example.com
   AULA_PASSWORD=your_password
   ```

### Option 3: Environment Variables

Set environment variables directly:

```bash
export AULA_USERNAME=your_email@example.com
export AULA_PASSWORD=your_password
```

## Quick Start

```python
from aula_client import AulaClient

# Create client instance
client = AulaClient("your_email@example.com", "your_password")

# Login to Aula
if client.login():
    # Update all data
    client.update_data()
    
    # Get children information
    children = client.get_children()
    print(f"Found {len(children)} children")
    
    # Check for unread messages
    messages = client.get_unread_messages()
    if messages:
        print(f"Unread message from: {messages['sender']}")
        print(f"Subject: {messages['subject']}")
    
    # Get weekly plans
    weekly_plans = client.get_weekly_plans()
    for child_name, plan in weekly_plans.items():
        print(f"Weekly plan for {child_name}: {len(plan)} characters")
```

## Usage Examples

### Basic Setup

```python
import os
from aula_client import AulaClient

# Get credentials from environment variables (recommended)
username = os.getenv('AULA_USERNAME')
password = os.getenv('AULA_PASSWORD')

client = AulaClient(username, password)
```

### Authentication

```python
# Login to Aula
if client.login():
    print("Successfully logged in!")
else:
    print("Login failed")
```

### Getting Data

```python
# Update all data from Aula
client.update_data()

# Get basic information
children = client.get_children()
child_names = client.get_child_names()
institutions = client.get_institutions()

# Get specific data types
unread_messages = client.get_unread_messages()
weekly_plans = client.get_weekly_plans()
homework = client.get_homework_assignments()
reminders = client.get_reminder_lists()
```

### School Schedule

```python
# Get school schedule for the next 7 days
schedule = client.get_school_schedule(days=7)

if schedule.get('data', {}).get('events'):
    events = schedule['data']['events']
    for event in events:
        print(f"Event: {event.get('title')} at {event.get('start')}")
```

### Custom API Calls

```python
# Make a custom API call
result = client.custom_api_call("?method=profiles.getProfilesByLogin")

# POST request with data
post_data = '{"key": "value"}'
result = client.custom_api_call("?method=some.endpoint", post_data)
```

### Widget Management

```python
# Get available widgets
widgets = client.get_widgets()
print(f"Available widgets: {widgets}")

# Get token for specific widget
token = client.get_token("0029")  # Min Uddannelse widget
```

## API Endpoints

The client supports multiple API endpoints:

- **Main Aula API**: `https://www.aula.dk/api/v20`
- **Min Uddannelse**: `https://api.minuddannelse.net/aula`
- **Meebook**: `https://app.meebook.com/aulaapi`
- **Systematic**: `https://systematic-momo.dk/api/aula`
- **EasyIQ**: `https://api.easyiqcloud.dk/api/aula`

## Widget IDs

Common widget IDs used by the client:

- `0029`: Min Uddannelse weekly plans
- `0004`: Meebook weekly plans
- `0062`: Systematic reminder lists
- `0001`: EasyIQ weekly plans
- `0030`: Min Uddannelse homework assignments

## Data Structure

### Children Information
```python
children = client.get_children()
# Returns list of dicts with keys: id, name, userId, institutionProfile
```

### Messages
```python
messages = client.get_unread_messages()
# Returns dict with keys: subject, sender, text
```

### Weekly Plans
```python
weekly_plans = client.get_weekly_plans()
# Returns dict mapping child first name to HTML content
```

## Error Handling

The client includes comprehensive error handling:

```python
try:
    if not client.login():
        print("Login failed - check credentials")
        return
    
    if not client.update_data():
        print("Failed to update data")
        return
        
except Exception as e:
    print(f"Error: {e}")
```

## Security Notes

- Store credentials securely (use environment variables)
- The client handles CSRF tokens automatically
- Sessions are maintained for efficient API calls
- Tokens are cached and reused when possible

## Limitations

- Requires valid Aula credentials
- Some features depend on specific widgets being available
- API rate limits may apply
- Some messages require MitID authentication

## Troubleshooting

### Common Issues

1. **Login fails**: Check credentials and ensure they're valid
2. **No data returned**: Some schools may not have all features enabled
3. **Widget not found**: Different schools use different widget providers
4. **API errors**: Check network connection and API availability

### Debug Mode

Enable debug logging to see detailed API interactions:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## Contributing

This client is extracted from a Home Assistant integration. Feel free to extend it with additional features or improvements.

## License

This project is based on the original Home Assistant integration and maintains the same license terms.
