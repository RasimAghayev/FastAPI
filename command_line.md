``python3 -m pip install --upgrade pip``
``pip install virtualenv``
python -m venv env
source env/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn main:app --reload