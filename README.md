Online Voting System

This is a secure, web-based Online Voting System developed using Python and the Django framework. The project aims to address the challenges of traditional voting, such as security vulnerabilities and low voter turnout, by providing an efficient and convenient platform for conducting elections in organizations and universities.

✨ Features

The system is divided into two main modules with distinct functionalities for different user roles.

👨‍⚖️ Admin Features
* **Secure Login**: Admins have a dedicated login portal.
* **Election Management**: Full CRUD (Create, Read, Update, Delete) functionality for managing election events.
* **Candidate Management**: Ability to add, update, and delete candidates for specific elections.
* **Result Oversight**: View detailed voting results and declare the winner of any election.

🙋 User Features
* **User Registration & Profile**: Users can create an account, log in, and manage their profile details.
* **View Elections**: View separate lists for "Ongoing" and "Expired" elections.
* **Secure Voting**: Cast a secure vote in any ongoing election. The system ensures that a user can only vote once per election.
* **View Results**: See the final results and the winner of any expired election.

🛠️ Tech Stack

* **Backend**: Python, Django
* **Frontend**: HTML, CSS, JavaScript
* **Database**: MySQL
* **Local Development Server**: XAMPP Server (Apache & MySQL)

🚀 Getting Started

Follow these instructions to get a copy of the project up and running on your local machine for development and testing purposes.

Prerequisites

You need to have the following software installed:
* Python 3.x
* pip (Python package installer)
* XAMPP Server (or any other local server with MySQL)

Installation

1.  **Clone the repository**
    ```sh
    git clone [https://github.com/your-username/online-voting-system.git](https://github.com/your-username/online-voting-system.git)
    cd online-voting-system
    ```

2.  **Create a `requirements.txt` file**
    (If you don't have one already, create it to list all dependencies)
    ```sh
    pip freeze > requirements.txt
    ```
    Then, install the dependencies.
    ```sh
    pip install -r requirements.txt
    ```

3.  **Set up the Database**
    * Start the **Apache** and **MySQL** services in your XAMPP Control Panel.
    * Open phpMyAdmin by clicking the "Admin" button next to MySQL.
    * Create a new, empty database named `online_voting_db`.

4.  **Configure Settings**
    * Open `votingsystem_project/settings.py`.
    * Ensure the `DATABASES` configuration is pointing to your `online_voting_db` with the correct user and password.

5.  **Run Database Migrations**
    This will create all the necessary tables in your database.
    ```sh
    python manage.py makemigrations voting_app
    python manage.py migrate
    ```

6.  **Create a Superuser**
    This account will be used to access the admin panel.
    ```sh
    python manage.py createsuperuser
    ```
    Follow the prompts to create your admin account.

7.  **Run the Development Server**
    ```sh
    python manage.py runserver
    ```
    The project will be available at `http://127.0.0.1:8000/`.

##  kullanım

* **Admin Access**: Navigate to `http://127.0.0.1:8000/admin/` and log in with your superuser credentials to manage elections and candidates.
* **User Access**: Navigate to `http://127.0.0.1:8000/` to register as a new user, log in, and participate in elections.

## ⚠️ Limitations

* The system's security relies heavily on users maintaining the secrecy of their passwords. There is a potential risk of accounts being compromised.
* The integrity of the election results is dependent on accurate data entry by the administrator.
