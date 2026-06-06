1.activating environment
venv\Scripts\activate

2. Installing requirements
pip install -r requirements.txt

3. Database creation
create database microgrid_db;

4. Make migrations for all apps
python manage.py makemigrations accounts
python manage.py makemigrations microgrid_config
python manage.py makemigrations cyber_network
python manage.py makemigrations threat_scenarios
python manage.py makemigrations data_monitoring
python manage.py makemigrations analysis
python manage.py makemigrations security_mgmt
python manage.py makemigrations reports
python manage.py makemigrations dashboard

5. Apply all migrations
python manage.py migrate

6. Generate sample data
python generate_data.py

7. Collect static files
python manage.py collectstatic --noinput

8. Run the development server
python manage.py runserver