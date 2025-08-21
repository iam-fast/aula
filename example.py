#!/usr/bin/env python3
"""
Example usage of the standalone Aula API client

This script demonstrates how to use the AulaClient to interact with aula.dk
"""

import os
from dotenv import load_dotenv
from aula_client import AulaClient
import logging

# Load environment variables from .env file
load_dotenv()

# Set up logging
log_level = os.getenv('LOG_LEVEL', 'INFO').upper()
logging.basicConfig(level=getattr(logging, log_level))
logger = logging.getLogger(__name__)

def main():
    """Main example function"""
    
    # Get credentials from environment variables (for security)
    username = os.getenv('AULA_USERNAME')
    password = os.getenv('AULA_PASSWORD')
    
    if not username or not password:
        logger.error("Please set AULA_USERNAME and AULA_PASSWORD environment variables")
        logger.error("You can either:")
        logger.error("1. Create a .env file with your credentials (see .env.example)")
        logger.error("2. Set environment variables directly:")
        logger.error("   export AULA_USERNAME=your_email@example.com")
        logger.error("   export AULA_PASSWORD=your_password")
        return
    
    # Create client instance
    client = AulaClient(username, password)
    
    # Login to Aula
    logger.info("Logging in to Aula...")
    if not client.login():
        logger.error("Failed to login to Aula")
        return
    
    logger.info("Successfully logged in!")
    
    # Update all data
    logger.info("Updating data...")
    if not client.update_data():
        logger.error("Failed to update data")
        return
    
    # Get basic information
    children = client.get_children()
    logger.info(f"Found {len(children)} children:")
    
    for child in children:
        logger.info(f"  - {child['name']} (ID: {child['id']})")
    
    # Get child names
    child_names = client.get_child_names()
    logger.info(f"Child names: {child_names}")
    
    # Get institutions
    institutions = client.get_institutions()
    logger.info(f"Institutions: {institutions}")
    
    # Check for unread messages
    unread_messages = client.get_unread_messages()
    if unread_messages:
        logger.info("Unread message found:")
        logger.info(f"  Subject: {unread_messages.get('subject', 'No subject')}")
        logger.info(f"  Sender: {unread_messages.get('sender', 'Unknown')}")
        logger.info(f"  Text: {unread_messages.get('text', 'No text')[:100]}...")
    else:
        logger.info("No unread messages")
    
    # Get weekly plans
    weekly_plans = client.get_weekly_plans()
    if weekly_plans:
        logger.info("Weekly plans found:")
        for child_name, plan in weekly_plans.items():
            logger.info(f"  {child_name}: {len(plan)} characters")
    else:
        logger.info("No weekly plans found")
    
    # Get next week's plans
    next_weekly_plans = client.get_next_weekly_plans()
    if next_weekly_plans:
        logger.info("Next week's plans found:")
        for child_name, plan in next_weekly_plans.items():
            logger.info(f"  {child_name}: {len(plan)} characters")
    else:
        logger.info("No next week's plans found")
    
    # Get homework assignments
    homework = client.get_homework_assignments()
    if homework:
        logger.info("Homework assignments found:")
        for child_name, assignment in homework.items():
            logger.info(f"  {child_name}: {len(assignment)} characters")
    else:
        logger.info("No homework assignments found")
    
    # Get reminder lists
    reminders = client.get_reminder_lists()
    if reminders:
        logger.info("Reminder lists found:")
        for child_name, reminder in reminders.items():
            logger.info(f"  {child_name}: {len(reminder)} characters")
    else:
        logger.info("No reminder lists found")
    
    # Get school schedule
    logger.info("Fetching school schedule...")
    try:
        schedule = client.get_school_schedule(days=7)
        if schedule.get('data', {}).get('events'):
            events = schedule['data']['events']
            logger.info(f"Found {len(events)} school events in the next 7 days")
            for event in events[:3]:  # Show first 3 events
                logger.info(f"  - {event.get('title', 'No title')} at {event.get('start', 'No time')}")
        else:
            logger.info("No school events found")
    except Exception as e:
        logger.error(f"Error fetching school schedule: {e}")
    
    # Example of custom API call
    logger.info("Making custom API call...")
    try:
        result = client.custom_api_call("?method=profiles.getProfilesByLogin")
        if result.get('status', {}).get('message') == 'OK':
            logger.info("Custom API call successful")
        else:
            logger.warning("Custom API call returned unexpected result")
    except Exception as e:
        logger.error(f"Error making custom API call: {e}")

if __name__ == "__main__":
    main()
