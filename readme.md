# Blogs App
- The Blogs App is a custom web application built with Python and the Django framework. It allows users to read, create, and manage blog posts. The project uses a local SQLite database (db.sqlite3) to store content and user data, including a pre-configured admin account for easy dashboard access. It also handles user uploaded files through a dedicated media directory. To run it, users simply activate the virtual environment and start the local development server using.

- A fully functional and responsive blog application built with Django. Users can read, create, edit, and delete their own blog posts, as well as leave comments.

## 🚀 Features
* Home Page
* Blog List Page Where easily user can Create a blog, Read (View), Update (Eidt), and Delete (CRUD) Posts
* Responsive UI

## ⚙️ How to Run Locally
- Clone the repository:
  git clone [https://github.com/nazmulalibiswas/BlogsApp.git](https://github.com/nazmulalibiswas/BlogsApp.git)

### 1. Install Virtual Environments
- **In the root directory of project**
  ```bash
  python -m venv env
  ```
- **On Windows:**
  ```bash
  env\Scripts\activate
  ```
- **On macOS/Linux:**
  ```bash
  source env/bin/activate
  ```
*(Note: If the `env` folder doesn't work across different OS, you can delete it and recreate it using `python -m venv env`)*

### 2. Install Dependencies
Make sure all necessary packages are installed. If there is a `requirements.txt` file in the folder, run:
```bash
pip install -r requirements.txt
```
### 3. Apply Database Migrations
To ensure your local `db.sqlite3` database has all the necessary tables for the blog, run:
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create or Run a Superuser (Admin Account)
To manage blog posts, categories, and users, you need an admin account.(username, email, password):
- Admin Account (Superuser)
A superuser account is already created and saved in the included db.sqlite3 database. You can use the following credentials to access the admin dashboard:
- Username: nazmulalibiswas
- Password: 1
- (If you ever need to create another admin account, you can run: python manage.py createsuperuser)

### 5. Run the Local Server
Now you are ready to start the application! Run the following command:
```bash
python manage.py runserver
```
### 6. View the Project in Your Browser
Open your favorite web browser and go to:
- **Main Website:** [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- **Admin Dashboard:** [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/) (Log in with the superuser account you just created).

# Contributing
Contributions are always welcome! Feel free to fork this repository, create a new branch, and submit a pull request.

# Author
Md. Nazmul Ali Biswas (nazmulalibiswas)
- Fullstack Engineer & Tech Enthusiast
- Contact: nazmulalibiswas.dev@gmail.com

