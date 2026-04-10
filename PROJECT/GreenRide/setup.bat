@echo off
echo Creating virtual environment...
python -m venv .venv

echo Activating virtual environment...
call .venv\Scripts\activate

echo Installing requirements...
pip install -r greenride_backend/requirements.txt

echo.
echo Setup complete! To start your server, run:
echo call .venv\Scripts\activate
echo cd greenride_backend
echo python manage.py runserver
pause
