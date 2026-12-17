# FROM apache/airflow:3.3.1

# COPY requirements.txt /requirements.txt

# RUN pip install --no-cache-dir \
#     --constraint "https://raw.githubusercontent.com/apache/airflow/constraints-3.3.1/constraints-3.13.txt" \
#     "apache-airflow==3.3.1" \
#     -r /requirements.txt


FROM apache/airflow:3.3.1

COPY requirements.txt /requirements.txt

# Install Airflow and its providers using official Airflow constraints
RUN pip install --no-cache-dir \
    --constraint "https://raw.githubusercontent.com/apache/airflow/constraints-3.3.1/constraints-3.13.txt" \
    "apache-airflow==3.3.1" \
    "apache-airflow-providers-papermill==3.13.2"

# Install remaining application dependencies separately
RUN pip install --no-cache-dir \
    "pandas==3.0.5" \
    "python-dotenv==1.2.2" \
    "requests==2.34.2" \
    "supabase>=2,<3"
