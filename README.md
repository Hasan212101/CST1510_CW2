# CST1510 Data App

An interactive Streamlit web application for exploring records, viewing charts, managing data, and asking AI questions about the dataset.

**Data:** Dataset stored in `DATA/raw.csv` and loaded into `DATA/app.db` (`python3 load_data.py`).

## Run it

```bash
python3 -m pip install -r requirements.txt
python3 load_data.py
streamlit run main.py


To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your key in it (never upload that file).

## What is in it

| File | Job |
|---|---|
| `load_data.py` | copies the dataset into the database |
| `main.py`, `pages/` | the Streamlit app |
| `app_model/` | the code: database, users, data, login state, AI |