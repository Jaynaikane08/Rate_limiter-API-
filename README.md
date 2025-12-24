
# Flask Rate Limiting API

This project demonstrates a basic rate-limiting mechanism implemented using Flask.
It limits the number of requests a client (identified by IP) can make within a fixed time window.

## Features

- Built with Flask
- Simple in-memory rate limiting
- Limits requests per IP
- Configurable request limit and time window
- JSON responses

## How Rate Limiting Works

- Each IP is allowed 5 requests
- Time window is 10 seconds
- Requests exceeding the limit are blocked
- Old requests expire automatically

## Project Structure

app.py
README.md

## Requirements

- Python 3.x
- Flask

Install Flask:

pip install flask

## Configuration

You can modify the rate limit using:

max_request = 5
max_time = 10

## API Endpoints

### GET /request

Returns stored request timestamps for each IP.

### POST /request/<ip>

Checks rate limit for the given IP.

Success Response:
{
  "message": "Here is your data"
}

Rate Limit Exceeded:
{
  "error": "Too many requests, try again later"
}

## Running the Application

python app.py

Server runs at:
http://127.0.0.1:5000

## Notes

- Uses in-memory storage (resets on restart)
- Not recommended for production
- Use Redis or Flask-Limiter for real applications

## Purpose

- Flask practice
- Understanding rate limiting
- Backend learning and interviews
