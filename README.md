# CST1510 Data App

An interactive Streamlit web application for exploring records, viewing charts, managing data, and asking AI questions about the dataset.

## Links
- **Live App:** https://hasan21d.streamlit.app
- **GitHub Repository:** https://github.com/Hasan212101/CST1510_CW2

## Data & Setup
- **Dataset:** Stored in `DATA/raw.csv` and loaded into `DATA/app.db` via `python3 load_data.py`.
- **Secrets:** To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your key in it (never upload that file).

## Run it
```bash
python3 -m pip install -r requirements.txt
python3 load_data.py
streamlit run main.py
```

## Running Test
```bash
pytest
```
