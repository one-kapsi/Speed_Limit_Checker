# Speed Limit Control System

A Python-based CLI tool that I designed to calculate average vehicle speed over a sectional speed measurement zone, issue speeding tickets, and track repeat offenders using a JSON database.

## The Backstory
The idea for this project came to life while I was driving on a highway. 
While passing through a sectional speed measurement zone (odcinkowy pomiar prędkości in Polish), I started wondering how the system handles the data under the hood. Instead of just driving by, I decided to replicate that exact logic in Python. Just for fun and practice.

---

## Features and Architecture
The system consists of two main Python scripts that share a unified JSON data layer:

1. speed.py (Main Application):
   * Accepts entry time, exit time, and license plate numbers via command-line arguments (e.g. 10:00:00 10:10:00 KR1234).
   * Calculates the travel time and average speed over a fixed 10 km distance, where speed limit is 100 km/h
   * If a violation occurs, it reads the database, increments the ticket counter for that specific plate (tracking repeat offenders), and saves it back.
2. generator.py (QA Testing Tool):
   * A test data seeding tool (Database Seeder).
   * Generates a configurable mock database of 10 unique randomized license plates with pre-existing ticket counts to simulate a production environment for testing.

---

## Data Structure (JSON)
The system utilizes a Python Dictionary ({}) mapped directly to a plates.json file.

```json
{
    "KR84213": 3,
    "GD19452": 1,
    "WA74012": 5
}
Getting Started
Prerequisites
Python 3.x Installed

1. Seed the Test Database (Optional)
To simulate an existing database with 10 random vehicles before running the main script, execute the generator:

Bash
python generator.py
2. Run the Speed Measurement Script
Provide the entry time, exit time, and the license plate number as arguments:

Bash
python speed.py <entry_time> <exit_time> <plate_number>
Example 1: Speeding Violation (Ticket Issued / Counter Incremented)
Bash
python speed.py 10:00:00 10:02:00 KR12345
Output: ticket! Average speed was 300. Number of tickets for KR12345 is 1 (or incremented if already present).

Example 2: Clean Drive (No Ticket)
Bash
python speed.py 10:00:00 10:10:00 KR12345
Output: No ticket! Average speed was 60.

Enjoy! :) 