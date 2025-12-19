# Sample Elasticsearch Project
This is a repository containing some sample code to show python basics in combination with ElasticSearch and a docker deployment.
The project demonstrates a simple application that sets up a local Elasticsearch node, provides it with sample data and executes basic queries on it.

## How to run

### Installation
In this project, I used [docker](https://www.docker.com/) to run an instance of Elasticsearch.
1. Clone the project: `git clone <url>`
2. Build and run the container: `docker compose up -d` (note: may take a bit of time. Verify with `curl -u elastic:<pw> https://localhost:9200`)
3. It is recommended that you use a virtual environment using `venv`. This helps you control the dependencies and avoid a system-wide installation. You can use it like so: `python -m venv .venv`, followed by `source .venv/bin/activate`
4. Install the requirements: `pip install -r requirements.txt`
4. Run the python files with the python interpreter: `python main.py`


### Environment variables
The following environment variables are available:
- `ELASTIC_URL`
- `ELASTIC_PASSWORD` (must be set)
- `ELASTIC_USERNAME`

Either set them in your local environment or use a .env file (for example, use `cp .env.example .env`)

### Certificate trust & password
Only ignore trusting the certificate if you work with a local instance. In production, a secrets manager could prove more useful than an .env file.

## General information

### Sample queries
In the project, I included a couple of sample queries to demonstrate a very basic search using the python Elasticsearch API.
You can find more details in the code, but generally the queries try to demonstrate the `range`, `match` and `term` capabilities.

### Todos
- Improve compose file
- Implement bulk indexing
- Add more docstrings and comments
- Add type hinting
- Improve general error handling
- Add unit tests
- Handle ES errors gracefully
