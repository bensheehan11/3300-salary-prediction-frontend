# 3300-salary-prediction-frontend
# Salary Prediction Front End

This project is a Flask front end web application for the BAIS:3300 salary prediction assignment.

The application provides a web form where users choose input values from dropdown menus. The form sends the selected values to a separate Flask API server running on Azure. The API server returns a predicted salary as JSON, and the front end displays the result to the user.

## Project Overview

This project includes:

- A Flask web application
- HTML templates using base.html and index.html
- Bootstrap 5.3 styling
- Required dropdown form inputs
- A POST request to the salary prediction API
- A returned salary prediction displayed on the page

## API Server

The front end sends requests to the deployed API server:

https://salary-prediction-api-beejhme8gce4euc2.centralus-01.azurewebsites.net/predict

## Technologies Used

- Python
- Flask
- Requests
- Bootstrap 5.3
- Azure App Service
- GitHub