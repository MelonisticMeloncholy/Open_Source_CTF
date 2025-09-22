# run.py
from app import create_app

app = create_app()

# This part is only for running locally without Docker (e.g., 'python run.py')
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)